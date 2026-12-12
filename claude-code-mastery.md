# Mastering Claude Code: A Complete Guide

A structured roadmap to using Claude Code efficiently and effectively.

---

## 1. Fundamentals

- [ ] **What is Claude Code?** — Understanding the CLI, desktop app, web app, and IDE extensions
- [ ] **Installation & Setup** — Installing on macOS, Linux, and Windows; verifying the install
- [ ] **First Conversation** — How Claude Code reads your project, asks clarifying questions, and proposes plans
- [ ] **Core Loop** — Prompt → Plan → Execute → Verify (the rhythm of every session)
- [ ] **Permission Modes** — Default, accept-edits, plan, bypass-permissions, and auto; when to use each
- [ ] **Exit Codes & Sessions** — `/exit`, `/clear`, session continuity, and context limits

## 2. Project Awareness

- [ ] **Reading the Working Directory** — How Claude Code scans files, package.json, README, etc.
- [ ] **CLAUDE.md Files** — Project-level, user-level, and local memory for persistent instructions
- [ ] **`.claude/` Directory** — Settings, agents, commands, skills, workflows, hooks
- [ ] **Git Awareness** — Branch, status, recent commits; what Claude Code reads from `.git`
- [ ] **Monorepo Awareness** — How Claude Code handles multi-package workspaces

## 3. Configuration & Settings

- [ ] **Settings Hierarchy** — User (`~/.claude/settings.json`) vs. project (`.claude/settings.json`) vs. local (`.claude/settings.local.json`)
- [ ] **Permissions** — Allowlists for tools, sandboxed commands, default-deny vs. default-allow
- [ ] **Model Selection** — Opus, Sonnet, Haiku, Fable; when to pick each; fast mode
- [ ] **Environment Variables** — API keys, debug flags, telemetry, custom endpoints
- [ ] **Theme & UI** — Colors, status line, keybindings

## 4. Slash Commands & Skills

- [ ] **Built-in Commands** — `/help`, `/clear`, `/compact`, `/config`, `/model`, `/init`, `/review`
- [ ] **Custom Slash Commands** — `.claude/commands/*.md` files; arguments and frontmatter
- [ ] **Skills** — Packaged instructions for recurring tasks (review, simplify, security-review, etc.)
- [ ] **Plugin Skills** — Loading and scoping skills to specific directories
- [ ] **Invoking Skills** — `/skill-name` syntax, when to invoke vs. when to follow defaults

## 5. The Agent System

- [ ] **Subagents** — What they are, when they help, when they hurt
- [ ] **Agent Types** — `claude`, `Explore`, `Plan`, `general-purpose`, `claude-code-guide`, `statusline-setup`
- [ ] **Fork vs. Fresh** — Inheriting context vs. starting clean
- [ ] **Isolation Modes** — `worktree` and `remote` for safe parallel work
- [ ] **Model & Effort Overrides** — Picking the right cost tier per task
- [ ] **Briefing an Agent** — Writing clear prompts, pointing at files, stating what you've ruled out
- [ ] **SendMessage** — Continuing a running agent vs. starting a new one
- [ ] **ListAgents** — Discovering teammates and sibling sessions

## 6. Tool Mastery

- [ ] **Read, Edit, Write** — File operations, when to prefer each, `replace_all`
- [ ] **Glob & Grep** — Finding files and patterns across a repo
- [ ] **Bash** — Running shell commands, timeouts, background mode, sandbox
- [ ] **Agent Delegation** — Using the Agent tool vs. running tools inline
- [ ] **WebFetch & WebSearch** — Pulling external documentation on demand
- [ ] **TodoWrite / Task Tracking** — Breaking work into trackable steps
- [ ] **ScheduleWakeup & Loop** — Polling, recurring tasks, autonomous workflows
- [ ] **CronCreate / CronDelete / CronList** — Scheduled jobs (after loading via ToolSearch)
- [ ] **NotebookEdit** — Working with Jupyter notebooks
- [ ] **DesignSync** — Syncing designs (when available)

## 7. Context Management

- [ ] **The Context Window** — What fits, what doesn't, when summarization kicks in
- [ ] **Compaction** — `/compact` and automatic summarization
- [ ] **Reading Strategy** — Use offset/limit, prefer dedicated tools over `cat`
- [ ] **Tool Result Hygiene** — Reading only what you need from large outputs
- [ ] **Caching** — How the prompt cache works, what invalidates it, cost implications
- [ ] **Memory Directory** — Persistent facts at `~/.claude/projects/-root/memory/`

## 8. Memory & Persistent Knowledge

- [ ] **Memory File Format** — Frontmatter, types (`user`, `feedback`, `project`, `reference`)
- [ ] **MEMORY.md Index** — One-line pointers, how recall works
- [ ] **What to Save** — User preferences, recurring feedback, project context
- [ ] **What NOT to Save** — Repo facts, git history, ephemeral context
- [ ] **Linking Memories** — `[[slug]]` cross-references
- [ ] **Updating & Deleting** — When memories become wrong or redundant

## 9. Workflows & Automation

- [ ] **Workflow Tool** — When to use it vs. plain Agent calls
- [ ] **Opt-in Conditions** — Ultracode, explicit asks, slash commands invoking it
- [ ] **Workflow Patterns** — Pipeline, parallel, fan-out, verify-then-fix
- [ ] **`meta` Block** — Required `name`, `description`, `phases`
- [ ] **Size Discipline** — Default guidelines, dynamic override via `/config`
- [ ] **Workflow Authoring** — The `workflow-authoring` skill before writing a script
- [ ] **Resume** — `resumeFromRunId`, positional caching, when to stop and resume

## 10. Hooks

- [ ] **What Hooks Do** — Interception of tool calls and lifecycle events
- [ ] **Hook Types** — `PreToolUse`, `PostToolUse`, `Stop`, `SessionStart`, etc.
- [ ] **Common Patterns** — Auto-format, block dangerous commands, log runs
- [ ] **Writing Hooks** — Settings-based vs. script-based; matching tools by name

## 11. Customization & Plugins

- [ ] **Themes** — Visual customization
- [ ] **Status Line** — Custom info shown at the bottom of the terminal
- [ ] **Keybindings** — Rebinding keys, chord shortcuts via `~/.claude/keybindings.json`
- [ ] **Plugins** — Bundles of skills, commands, hooks, agents
- [ ] **Plugin Authoring** — The `plugin-authoring` skill

## 12. Permissions & Safety

- [ ] **Permission Modes** — Detailed: default, accept-edits, plan, bypass, auto
- [ ] **Allowlists** — Granular tool/command allow rules
- [ ] **Denied Calls** — What to do when the user declines a tool use
- [ ] **Hard Reversibility** — Confirming before deletes, pushes, sends, publishes
- [ ] **Untrusted Data** — Treating downloads, archives, and external content as adversarial
- [ ] **`curl --form-string`** — Why form-string (not `-F`) for untrusted values
- [ ] **Sandbox Mode** — When to enable, how it constrains Bash

## 13. Collaboration & Sessions

- [ ] **Remote Sessions** — Sessions running in the cloud; messaging constraints
- [ ] **Remote Control** — Controlling other machines from this one
- [ ] **Team Workflows** — Shared CLAUDE.md, shared commands, shared skills
- [ ] **PR/Issue Etiquette** — Writing good PR bodies, not auto-bumping version, proper attribution

## 14. Version Control Workflows

- [ ] **Git Integration** — Status, diff, log, branches, blame, worktrees
- [ ] **Branch Hygiene** — Don't commit on default branch, branch first for big changes
- [ ] **Commit Messages** — Conventional commits, body, attribution lines
- [ ] **PR Bodies** — Summary, test plan, screenshots, generated-with notice
- [ ] **Secrets** — Never commit `.env`, `.claude/settings.local.json`, credentials
- [ ] **Hooks + Git** — Pre-commit checks via hooks

## 15. Testing, Review & Quality

- [ ] **The `code-review` Skill** — Levels (low → max), `--comment`, `--fix`, `--max-findings`
- [ ] **The `simplify` Skill** — Reuse, simplification, cleanup without bug hunting
- [ ] **The `security-review` Skill** — Defensive security focus
- [ ] **`ReportFindings`** — Typed findings for code-review output
- [ ] **Verification Discipline** — Re-running tests, checking diffs, reporting outcomes faithfully

## 16. Running & Debugging Apps

- [ ] **The `run` Skill** — Launching the project's app to confirm a change
- [ ] **Project Type Detection** — CLI, server, TUI, Electron, browser-driven, library
- [ ] **Reading Output** — Logs, traces, screenshots, error messages
- [ ] **Iterating** — Fix → re-run → verify, no premature "done"

## 17. Efficient Prompting

- [ ] **Be Specific** — File paths, line numbers, expected behavior
- [ ] **State What's Ruled Out** — Don't make Claude re-derive prior decisions
- [ ] **Reference Existing Code** — `file_path:line_number` clickable links
- [ ] **One Task at a Time** — Don't bundle unrelated work in a single prompt
- [ ] **Give Constraints** — "Don't change X", "Use Y", "Match existing style"
- [ ] **Ask for Plans** — When work spans many files or risks side effects
- [ ] **Iterate on the Plan** — Refine before execution begins

## 18. Cost & Performance

- [ ] **Model Tier Choice** — Opus for hard reasoning, Sonnet default, Haiku for cheap tasks
- [ ] **Effort Levels** — `low` / `medium` / `high` / `xhigh` / `max`
- [ ] **Context Bloat** — Trimming unnecessary reads, summarizing early
- [ ] **Cache Hits** — Reusing context across turns when possible
- [ ] **Background Runs** — `run_in_background` for long commands

## 19. Common Pitfalls

- [ ] **Delegating What You Should Do Inline** — Wasted tokens, lost detail
- [ ] **Spawning Agents Without a Plan** — Brief is the only context they get
- [ ] **Ignoring Denied Calls** — Adjust, don't retry verbatim
- [ ] **Forgetting the User** — Confirm before hard-to-reverse actions
- [ ] **Skipping Verification** — Reporting success without checking
- [ ] **Treating Background Summaries as Final** — They drop detail
- [ ] **Hallucinating File Paths** — Verify with Read/Glob before recommending

## 20. Resources & References

- [ ] **Official Docs** — `claude.com/claude-code`
- [ ] **Anthropic API Reference** — Model IDs, pricing, parameters
- [ ] **The `claude-api` Skill** — Live reference for SDK and API
- [ ] **CLAUDE.md in Real Repos** — Study well-maintained examples
- [ ] **Community Skills & Plugins** — Discover via `/plugin` and directories

---

## Suggested Learning Order

1. **Fundamentals + Project Awareness + Configuration** — get the basics down
2. **Slash Commands + Tool Mastery** — daily-driver proficiency
3. **Context Management + Memory** — keep long sessions productive
4. **Subagents + Workflows** — parallelize and automate
5. **Hooks + Customization + Plugins** — tailor to your workflow
6. **Review Skills + Testing** — quality assurance
7. **Permissions + Safety + Pitfalls** — operate safely at scale

Track your progress by checking off items as you internalize them.
