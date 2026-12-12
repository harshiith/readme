# IPA Build Process — Learning Roadmap

A progressive guide to understanding how an iOS app becomes an `.ipa` file, and how that maps onto a Jenkins pipeline. Work top-to-bottom; each level builds on the previous.

---

## Level 0 — What is an IPA?

**Term: IPA (iOS App Store Package)**
A ZIP archive (with a different extension) that contains your compiled app and metadata, structured so iOS can install it.

```
MyApp.ipa
└── Payload/
    └── MyApp.app/        ← the actual bundle iOS installs
        ├── MyApp         ← Mach-O executable
        ├── Info.plist    ← bundle metadata
        ├── Assets.car    ← compiled assets
        ├── *.dylib / Frameworks/
        ├── _CodeSignature/  ← signature data
        └── embedded.mobileprovision  ← provisioning profile (for dev/ad-hoc)
```

**Why this matters for Jenkins:** the entire pipeline's job is to produce this artifact deterministically, from a Git commit, on a clean machine.

---

## Level 1 — Apple's Three Identities

Every Apple developer works with three identities. You cannot skip any of them.

| Identity | What it is | Where it lives | Lifetime |
|---|---|---|---|
| **Apple Developer Account** | A paid membership that gives you API access | developer.apple.com | $99/year (individual or org) |
| **App ID (Bundle Identifier)** | A reverse-DNS string like `com.company.myapp` that uniquely names your app | Developer Portal → Identifiers | Permanent per app |
| **Certificate** | A cryptographic identity that *proves* "Apple has authorized this developer to sign code" | Keychain (`.cer` on disk + `.p12` for export) | 1 year, then renew |

### Certificate types you will meet

- **Apple Development Certificate** — signs builds that run on your own devices during development.
- **Apple Distribution Certificate** — signs builds that ship to TestFlight, App Store, or Ad-hoc distribution.
- **(.p12 / .pfx)** — a *password-encrypted* export of the certificate + private key, so Jenkins (a non-human machine) can use it.

**Pipeline insight:** Jenkins cannot sit at your laptop and read your Keychain interactively. You must export the signing identity once, store it as a secret, and feed it back in.

---

## Level 2 — Devices and Provisioning Profiles

A **provisioning profile** is a `.mobileprovision` file (a signed plist) that bundles three things together:

1. **App ID** — what app this profile is for.
2. **Certificates** — which developers are allowed to sign this app.
3. **Devices** — which physical iPhones/iPads may install it (only for development/ad-hoc).

### Profile flavors

| Flavor | Used for | Devices listed? | Expiration |
|---|---|---|---|
| **Development** | Debug builds, run on registered test devices | Yes | 1 year |
| **Ad-Hoc** | Distribute to a fixed list of testers without TestFlight | Yes | 1 year |
| **App Store** | Submit to Apple / TestFlight / enterprise | No (Apple handles it) | 1 year |

**Pipeline insight:** the profile name (UUID) gets embedded into the build, so the export step must pick the *right* profile for the *right* signing identity.

---

## Level 3 — Code Signing

Code signing is the act of cryptographically attaching your certificate to every executable, framework, and bundle inside the app. Without it, iOS refuses to launch the app.

### Three things the build needs to sign

1. The app bundle itself (top-level signature).
2. Every nested `.framework`, `.dylib`, embedded extension.
3. The `embedded.mobileprovision` (only for non-App-Store distribution).

### Signing modes

- **Automatic signing** — Xcode talks to Apple behind the scenes to manage certs and profiles. Convenient in Xcode, **brittle in CI**.
- **Manual signing** — you pick the certificate and profile explicitly. This is what Jenkins wants, because it's reproducible.

### Key tools

- `codesign` — the underlying macOS tool that does the actual signing.
- `security` — Keychain interaction (create, unlock, import identities).
- Xcode's build setting `CODE_SIGN_IDENTITY`, `CODE_SIGN_STYLE`, `PROVISIONING_PROFILE_SPECIFIER`, `DEVELOPMENT_TEAM`.

**Pipeline insight:** the canonical Jenkins pattern is:
1. Create a fresh Keychain on the build agent.
2. Unlock it with a known password.
3. Import the `.p12` (cert + key).
4. Set the Keychain as the *search* keychain so `codesign` finds the identity.
5. Clean up / delete the Keychain at the end of the build.

---

## Level 4 — The Build Pipeline (xcodebuild)

`xcodebuild` is the CLI front-end to the whole Xcode toolchain. Jenkins almost always calls it.

### The two-phase pattern

An IPA is produced in **two distinct steps** that must not be confused:

```
┌─────────────────────────────────────────────────────────────┐
│ Phase 1: ARCHIVE                                            │
│ xcodebuild archive \                                        │
│   -project MyApp.xcodeproj \                                │
│   -scheme MyApp \                                           │
│   -configuration Release \                                  │
│   -destination 'generic/platform=iOS' \                     │
│   -archivePath build/MyApp.xcarchive \                      │
│   CODE_SIGN_IDENTITY="Apple Distribution: ..." \            │
│   PROVISIONING_PROFILE_SPECIFIER="MyApp AppStore"           │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼ produces
                build/MyApp.xcarchive/
                  ├── Products/Applications/MyApp.app
                  ├── dSYMs/MyApp.app.dSYM
                  ├── Info.plist
                  └── ... (signed bundle)
                              │
┌─────────────────────────────────────────────────────────────┐
│ Phase 2: EXPORT                                             │
│ xcodebuild -exportArchive \                                 │
│   -archivePath build/MyApp.xcarchive \                      │
│   -exportPath build/export \                                │
│   -exportOptionsPlist ExportOptions.plist                   │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼ produces
                  build/export/MyApp.ipa   ← the artifact
```

### What `ExportOptions.plist` controls

```xml
<plist version="1.0">
<dict>
  <key>method</key>
  <string>app-store</string>           <!-- app-store | ad-hoc | development | enterprise | package -->
  <key>teamID</key>
  <string>ABCDE12345</string>
  <key>signingStyle</key>
  <string>manual</string>             <!-- or automatic -->
  <key>uploadSymbols</key>
  <true/>
  <key>uploadBitcode</key>
  <false/>
</dict>
</plist>
```

`method` decides:
- `app-store` → goes to TestFlight / App Store Connect.
- `ad-hoc` → goes to a fixed list of registered devices.
- `development` → for internal developer use.
- `enterprise` → in-house distribution (requires Enterprise account).
- `package` → wraps the IPA into a `.pkg` for some enterprise flows.

---

## Level 5 — Build Configurations & Schemes

You will see these terms in every Jenkinsfile:

- **Target** — a single product (app, framework, test bundle) inside the project.
- **Scheme** — a named collection that says "build this target with this configuration, run these tests, archive like this." Schemes are what `xcodebuild -scheme` references.
- **Configuration** — `Debug` vs `Release` (and any custom ones). Controls optimization, assertions, signing defaults. Always archive in `Release`.
- **Workspace** — `.xcworkspace` (not `.xcodeproj`) if you use CocoaPods, SPM workspaces, or have multiple projects. *Always* prefer `-workspace` over `-project` if one exists.

**Pipeline insight:** "Works on my machine" failures in CI usually mean the scheme wasn't shared, or the right configuration wasn't selected.

---

## Level 6 — Common Build Pipeline Steps (what Jenkins actually does)

A typical Jenkins `ipa` pipeline:

```
1. Checkout                  → git clone <repo>
2. Select agent              → a macOS agent label (e.g. "ios")
3. Resolve versions          → bump build number, read Marketing version
4. Install secrets           → load .p12, .mobileprovision, App Store Connect API key
5. Set up Keychain           → create temp keychain, unlock, import .p12, set search list
6. Bootstrap dependencies    → CocoaPods install / SPM resolve
7. Clean                     → xcodebuild clean
8. Archive                   → xcodebuild archive (Phase 1)
9. Export                    → xcodebuild -exportArchive (Phase 2)
10. Symbolicate / dSYM       → upload to Crashlytics / Firebase / App Store Connect
11. (Optional) Upload        → altool / xcrun altool / notarytool / App Store Connect API
12. Notify                   → Slack/email with build URL, version, commit
13. Cleanup                  → delete temp keychain, scrub secrets
```

---

## Level 7 — Fastlane (you'll see it in many Jenkinsfiles)

Fastlane is a Ruby-based automation layer over `xcodebuild`, `altool`, `gym`, `match`, `pem`, etc. Many teams replace raw `xcodebuild` calls with:

| Fastlane lane | What it does | Underlying tool |
|---|---|---|
| `match` | Syncs certificates and profiles across team/CI from a Git repo or storage backend | `security`, Developer Portal API |
| `gym` | Runs the archive + export pipeline | `xcodebuild` |
| `scan` | Runs tests | `xcodebuild test` |
| `pilot` | Uploads to TestFlight | `altool` / App Store Connect API |
| `deliver` | Submits to App Store | App Store Connect API |

**Why teams use it:** `match` solves the "we have 5 build agents and 3 developers, who has the cert?" problem by centralizing certs/profiles in an encrypted Git repo.

---

## Level 8 — Glossary

| Term | Meaning |
|---|---|
| **Mach-O** | The executable format on Apple platforms (`.app`'s main binary) |
| **dSYM** | Debug symbols, used to symbolicate crash reports after the fact |
| **Bitcode** | Deprecated (2024) Apple LLVM IR for re-compilation by Apple; mostly off now |
| **Bundle ID** | Same as App ID; reverse-DNS identifier like `com.company.app` |
| **Team ID** | 10-character prefix Apple assigns to your developer account; appears in certs and App Store Connect URLs |
| **UDID** | 40-character unique ID for a physical device, registered in the Developer Portal for dev/ad-hoc installs |
| **App Store Connect** | The web portal (formerly iTunes Connect) for managing TestFlight, App Store submissions, certificates, profiles, etc. |
| **App Store Connect API** | REST/JSON API (replacing the deprecated altool) for automating uploads from CI |
| **altool** | Legacy upload tool, deprecated; use `xcrun altool --upload-package` only as a fallback |
| **notarytool** | Apple's notarization service for macOS apps (you'll see it for Mac Catalyst or macOS builds, less for iOS) |
| **Keychain** | macOS credential store; in CI you create a temporary one |
| **Provisioning Profile UUID / Name** | `PROVISIONING_PROFILE_SPECIFIER` matches on the *name* (human-readable); `PROVISIONING_PROFILE` matches on UUID |
| **Sign Identity (SHA-1 hash)** | A stable identifier for a cert within the Keychain; the most reliable way to reference it in scripts |
| **CI Magic / Keychain partition IDs** | Apple-internal concepts; relevant only when debugging weird signing errors |
| **xcodebuild exit codes** | `0` success; `65` is the famous "command line arguments are wrong / signing failed" — *always check this first* |

---

## Level 9 — Common Failure Modes

When the Jenkins build breaks, it is almost always one of these:

1. **"Code signing failed: no signing identity found"**
   → Keychain not unlocked, or `.p12` not imported, or import target keychain ≠ login keychain.

2. **"Provisioning profile X doesn't include signing certificate Y"**
   → The cert you imported is not the one referenced in the profile. Re-issue profile or re-import correct `.p12`.

3. **"Build input files cannot be found" (CocoaPods)**
   → `pod install` wasn't run on the agent, or was run on the wrong Ruby.

4. **"App Store Connect operation failed: invalid credentials"**
   → App-specific password or API key expired/rotated.

5. **"xcodebuild: error: ... requires a provisioning profile"**
   → `PROVISIONING_PROFILE_SPECIFIER` is wrong, or the scheme's target has automatic signing turned on while you're trying to do manual.

6. **Archive succeeded, export fails with `IDEArchivePath is invalid`**
   → Most often: archiving for `iOS Simulator` instead of `generic/platform=iOS`. Always archive for `generic/platform=iOS`.

7. **"Could not find Developer Disk Image"**
   → The agent's Xcode version doesn't match the iOS SDK you targeted. Pin Xcode.

---

## Level 10 — Recommended Reading Order

1. Apple's *Distributing Apps to Registered Devices* (developer.apple.com).
2. `xcodebuild -help` and `man xcodebuild`.
3. The sample `ExportOptions.plist` generated by Xcode when you "Archive → Distribute" manually once — read it.
4. Fastlane's `match` docs, even if you don't adopt Fastlane, to understand the cert-lifecycle problem.
5. Your own team's last Jenkinsfile for `ios`, with this roadmap open in another tab.

---

## Quick Cross-Reference: Term → Jenkinsfile line

| Term | Typical Jenkinsfile variable |
|---|---|
| Apple ID email | `APPLE_ID` credential |
| App-specific password | `APP_SPECIFIC_PASSWORD` credential |
| `.p12` password | `KEYCHAIN_PASSWORD`, `P12_PASSWORD` |
| `.mobileprovision` path | `PROVISIONING_PROFILE_PATH` |
| Team ID | `TEAM_ID` |
| Bundle ID | read from `Info.plist` via `PlistBuddy` |
| Build number | `BUILD_NUMBER` (Jenkins env var, or git rev count) |
| Marketing version | read from `Info.plist` (e.g. `CFBundleShortVersionString`) |
| Method | `EXPORT_METHOD` (app-store / ad-hoc / development) |
| Xcode version | `XCODE_VERSION` env, e.g. `15.4` |
| Provisioning profile name | `PROVISIONING_PROFILE_NAME` |
| Signing identity | `CODE_SIGN_IDENTITY` env (full `Apple Distribution: Name (TEAMID)`) |
