# Repository notes

- Requires Python 3.14 or newer (`.python-version` pins 3.14); there are no declared dependencies or configured lint/typecheck commands.
- The project is managed with uv.
- The existing code must be used. The game logic cannot be changed or rewritten.
- Run the interactive game from the repository root with `python src/index.py`. `src/index.py` is the entrypoint; `src/luo_peli.py` selects one of the three game implementations.
- Install/sync dependencies with `uv sync`; start the Flask UI with `uv run python src/web.py` (local server on port 5000).
- Game flow is shared in `src/kps.py`; player-vs-player and AI behavior are implemented in the `src/kps_*.py` classes. Moves are the one-letter Finnish choices `k`, `p`, and `s`; invalid input ends a round.
- Keep the existing game rules and AI implementations intact; the web layer calls those classes rather than replacing their logic.
- UI checks use Robot Framework with RequestsLibrary; install test dependencies with `uv sync --group dev` and run them with `uv run robot --outputdir /tmp/opencode/kps-robot-results tests/ui.robot`. The suite starts and stops the Flask app itself on port 5001.
