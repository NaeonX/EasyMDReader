# Repository Guidelines

## Project Structure & Module Organization
`main.py` is the application entrypoint and currently contains the full PyQt5 UI, Markdown rendering, file I/O, and mode-switching logic. Runtime dependencies are listed in `requirements.txt`. Packaging is handled by `EasyMDReader_x64.spec` and `EasyMDReader_x86.spec` for PyInstaller builds. Generated artifacts belong in `build/` and `dist/`; treat both as output directories, not source locations. Sample content lives in `test.md`, and `changelog.md` tracks manual release notes.

## Build, Test, and Development Commands
Create a local environment and install dependencies with `python -m venv .venv` and `.\.venv\Scripts\pip install -r requirements.txt`.

Run the app locally with `python main.py`.

Build distributables with `pyinstaller EasyMDReader_x64.spec` or `pyinstaller EasyMDReader_x86.spec`. Output executables are written to `dist/`.

This repository does not currently define an automated test command. When adding tests, prefer a single entry command such as `pytest`.

## Coding Style & Naming Conventions
Follow PEP 8 with 4-space indentation and clear, small methods. Use `snake_case` for functions and variables, `PascalCase` for classes, and descriptive UI object names such as `read_preview` or `mode_button`. Keep Windows-specific behavior isolated near startup, as in `main.py`. If the app grows, move rendering, file handling, and UI widgets into separate modules instead of expanding `main.py`.

## Testing Guidelines
There is no committed test suite yet, so every change should include manual verification. At minimum, verify open/save flows, edit/read mode switching, live preview rendering, and PyInstaller packaging on the target architecture. If you add automated tests, place them under `tests/` and use file names like `test_markdown_rendering.py`.

## Commit & Pull Request Guidelines
Git history is not available in this workspace snapshot, so no repository-specific commit convention could be inferred. Use short, imperative commit subjects such as `Add TOC refresh after file open`. Pull requests should describe the user-visible change, list manual verification steps, and include screenshots for UI changes. Keep generated files from `build/` and `dist/` out of review unless the release artifact itself is the change.
