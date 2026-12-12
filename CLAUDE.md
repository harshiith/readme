# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A browser-based Snake game ("Snake Neon Quest") with a neon cyberpunk visual style. Flask serves the static frontend; the entire game runs client-side in JavaScript. The game includes a power-up/bonus-food system with 8 effect types (lightning, shield, ghost, magnet, freeze, rainbow, bomb, mirror).

## Commands

```bash
# Install the only dependency (Flask 2.3.3)
pip install -r requirements.txt

# Run the server (starts on http://localhost:5000, debug mode on)
python run_game.py
```

There is no test suite, linter, or build step — this is a small single-page app.

## Architecture

```
snake-game/
├── run_game.py                  # Launcher: adds cwd to sys.path, calls main()
├── requirements.txt             # flask==2.3.3
└── snake_game/
    ├── main.py                  # Entry point: Settings() → SnakeGameServer.start()
    ├── config/
    │   └── settings.py          # Settings(port/host/debug from env), neon color palette
    ├── server/
    │   ├── __init__.py          # (empty)
    │   ├── web_server.py        # SnakeGameServer — Flask app, two routes (/ and /api/colors)
    │   └── templates/index.html # UNUSED duplicate (see "Quirks" below)
    ├── core/                    # Pure Python game logic — NOT wired to the server
    │   ├── __init__.py          # Re-exports SnakeGame, Snake, Food, Point, BonusFood, PowerUpManager
    │   ├── snake_game.py        # Point, Snake, Food, SnakeGame (state + move loop)
    │   ├── bonus_food.py        # BonusFoodType enum (8 types), BonusFood class
    │   └── power_ups.py         # PowerUp, PowerUpManager (activation/expiry/magnet/mirror)
    ├── templates/
    │   └── index.html           # The actually-served template (basic, no power-up DOM)
    └── static/
        ├── css/style.css        # Neon theme, animations, responsive ≤700px
        └── js/
            ├── game.js          # SnakeGame class — THE actual game (loop, input, state)
            ├── particles.js     # ParticleSystem + Particle (per-type visual behaviors)
            └── animations.js    # BonusFruitRenderer (canvas fruit art) + PowerUpEffects
```

### Layering

- **Frontend is the game.** `game.js` runs the entire game loop, collision, food/power-up logic, scoring, mirror snake, and rendering. The Python core modules under `snake_game/core/` mirror that logic in Python but are not imported by the running server.
- **Server is a static host.** `web_server.py` exposes only `/` (HTML) and `/api/colors` (returns the neon palette JSON). No game state lives on the server.
- **Config injection.** The neon color palette flows: `Settings.colors` → `render_template('index.html', colors=...)` → embedded as `const gameColors = {{ colors | tojson }}` → read by `game.js` in its constructor.

### Power-up effects (8 types)

Defined as an enum `BonusFoodType` in `snake_game/core/bonus_food.py` and re-implemented as a string list in `static/js/game.js`. Each has matching canvas art in `animations.js` and particle behavior in `particles.js`:

| Type | Effect | Duration |
|------|--------|----------|
| `lightning` | Teleport head to safe random position | Instant |
| `shield` | Invincibility (wrap on walls, no self-kill) | 5s |
| `ghost` | Pass through own body | 5s |
| `magnet` | Pull regular food toward head | 3 foods |
| `freeze` | Half speed | 8s |
| `rainbow` | 2× points | 5 foods |
| `bomb` | Remove segments within Chebyshev distance 1 of head | Instant |
| `mirror` | Spawn mirrored snake that auto-collects food | 10s |

### Combo → bonus spawn

After 5 consecutive regular foods (`foods_for_bonus = 5`), a bonus fruit spawns at a random empty cell and disappears after 5s if not eaten.

## Quirks to know

- **`snake_game/server/templates/index.html` is dead.** The Flask app's `template_folder` resolves to `snake_game/templates/` (via `os.path.join(server_dir, '..', 'templates')`), so this richer-looking file with power-up DOM and extra script tags is never served. The actually-served template is `snake_game/templates/index.html`, which has *no* combo/power-up DOM — yet `game.js` references `#combo`, `#powerUpStatus`, `#powerUpNotification` and will throw on `getElementById` for missing nodes. If you wire these up, fix the served template, not the duplicate.
- **Python core is unused at runtime.** `snake_game/core/*.py` is not imported by the server. Treat it as a reference implementation or a parallel API to expose later (e.g., via `/api/state`).
- **Frontend owns game state.** High score is persisted in `localStorage` under `snakeHighScore` (`game.js:17`, `game.js:480`). There is no server-side persistence.
- **`debug=True`** in `web_server.py.start()` — Flask reloader is on. The server file path is added to `sys.path` in `run_game.py` so `from snake_game.main import main` works regardless of cwd.
- **Grid is 20×20**, canvas 600×600, cell size 30. Snake starts at center moving right.
