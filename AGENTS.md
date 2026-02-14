# Repository Guidelines

## Project Structure & Module Organization
- `index.html` is the single-page front end with inline CSS/JS and font imports.
- `dev-server.js` is a minimal static server for local preview.
- `server/hesui-tts/tts_server.py` hosts the TTS HTTP service; `server/hesui-tts/hesui-tts.service` is the systemd unit for production deployment.
- `.github/workflows/deploy-pages.yml` deploys the repository root to GitHub Pages.
- `sora-demo.ps1` and `sora-demo-prompt.txt` contain demo assets and are not part of runtime.

## Build, Test, and Development Commands
- `npm install` installs JavaScript dependencies (currently only `playwright`).
- `node dev-server.js` runs the static server at `http://127.0.0.1:5173` for local UI testing.
- `python server/hesui-tts/tts_server.py` starts the TTS server. Optional env vars: `HOST`, `PORT`, `VENV`.
- `npm test` is a placeholder and exits with an error; there is no automated test suite yet.

## Coding Style & Naming Conventions
- Match existing file style. JavaScript uses 2-space indentation, double quotes, and semicolons (see `dev-server.js`).
- Python uses 4-space indentation, type hints where helpful, and snake_case (see `server/hesui-tts/tts_server.py`).
- Keep UI changes inside `index.html` unless you are splitting assets for a clear reason; keep IDs/classes descriptive and consistent with the current naming.

## Testing Guidelines
- No tests are configured. If you add tests, prefer Playwright for UI flows and place them under a `tests/` folder with a clear naming pattern (e.g., `tests/ui.home.spec.js`).
- Update `package.json` scripts if you introduce a test runner.

## Commit & Pull Request Guidelines
- No Git history is available in this workspace. Use concise, imperative commit messages (e.g., "Add TTS voice validation").
- PRs should include a brief summary, linked issues (if any), manual test steps, and screenshots for UI changes.

## Security & Configuration Tips
- The TTS endpoint is public by design; keep input sanitization and the allowed voice list strict. Bind to `127.0.0.1` in production unless explicitly required otherwise.
- The static dev server is intended for local use only.
