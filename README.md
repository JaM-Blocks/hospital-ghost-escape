# Больница призраков (Hospital Ghost Escape)

A first-person browser horror game made by Johnnie and Millie, featuring five hospital floors, hiding crates, ghost encounters and a prison-escape challenge.

**Version:** 3.0

[Play Hospital Ghost Escape](https://hospital-ghost-escape.netlify.app/)

Use the on-screen arrows, arrow keys or WASD to move and turn. Press Space or the action button to leave a hiding crate or open the prison gate.

The game uses HTML, CSS, Canvas and Web Audio. It requires no dependencies or build step.

## Running locally

Open `dist/index.html` in a browser, or serve the project:

```sh
python3 -m http.server 8000 --directory dist
```

Open http://localhost:8000.

## Tests

In a Python virtual environment, run the browser checks from the repository root.

```sh
python3 -m pip install playwright
python3 -m playwright install chromium webkit
python3 tests/game.py
BROWSER=webkit python3 tests/game.py
```

The tests simulate touch and keyboard controls and check each floor's exit and the victory screen. The route checks run without waiting for ghost movement.

## Netlify

Netlify publishes `dist/` from the `main` branch of [JaM-Blocks/hospital-ghost-escape](https://github.com/JaM-Blocks/hospital-ghost-escape). The publish directory is set in `netlify.toml`.

## Source provenance

The original export identifies ChatGPT Site version 9 (source commit `541af2d37216622d682efb7c90aa093e3c77d014`). The initial GitHub release preserves the exported `dist/index.html` byte for byte.
