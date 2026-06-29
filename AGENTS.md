# Repository Guidelines

## Project Structure & Module Organization
This repository is currently minimal:
- `README.md` contains the project title and should be kept current as the project grows.
- `test.txt` is the only other tracked file and appears to be sample content.
- Add source code under a clear top-level directory such as `src/`, and place tests in `tests/` or alongside the code if the language convention prefers that layout.

## Build, Test, and Development Commands
There is no build system or package manager configured yet. When commands are added, document them here and keep them reproducible. Typical examples:
- `npm test` for automated tests
- `npm run build` for production builds
- `make dev` for local development loops

If you introduce tooling, prefer adding a single entry point in `package.json`, `Makefile`, or an equivalent project manifest.

## Coding Style & Naming Conventions
No formatter or linter is configured in this repository yet. Until one is added:
- Use consistent indentation within each file type.
- Keep names descriptive and stable.
- Use lower-case, kebab-case names for files and directories where practical, for example `src/data-loader.js`.

If you add a formatter or linter, record the exact command here and run it before submitting changes.

## Testing Guidelines
There is no test framework configured. When tests are added:
- Name test files so they are easy to discover, such as `*.test.js` or `test_*.py`.
- Keep tests focused on one behavior per case.
- Document the command used to run the full test suite.

## Commit & Pull Request Guidelines
Recent commit messages in the repository are short and imperative, such as `first commit` and `text edit`. Follow the same style:
- Keep commit subjects brief and specific.
- Use the present tense and avoid punctuation-heavy messages.

Pull requests should include a short summary of the change, any setup notes, and screenshots only when the change is visual or user-facing.

## Agent Notes
Before editing, check whether a file already exists and avoid overwriting user work unless explicitly requested.
