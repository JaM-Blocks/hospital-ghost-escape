# Больница призраков (Hospital Ghost Escape) v3.1.0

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

## Language and narration

Tap EN or RU to open the language picker. You can switch during play.
Read aloud uses the browser's speech engine after a gesture and starts off.
The game remembers both settings locally. Use `?lang=en&read=1` or
`?lang=ru&read=0` to override them on launch.

Run `python3 -m http.server 8000 --directory dist` from the repository root.
At http://localhost:8000, start a round, change language, and check that
the current round continues. Check the prompts with Read aloud on and off.
