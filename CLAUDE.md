# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project State

This is a minimal practice/scaffold repository. No build system, package manager, or source code has been added yet. The only tracked files are `README.md`, `AGENTS.md`, and `test.txt`.

## Commands

No commands are configured yet. When tooling is added, document it here. Expected entry points per AGENTS.md:

- `npm test` — automated tests
- `npm run build` — production build
- `make dev` — local development loop

Prefer a single manifest entry point (`package.json`, `Makefile`, or equivalent) when introducing tooling.

## Structure Conventions

- Source code goes under `src/`; tests go in `tests/` or alongside code per language convention
- File and directory names: lower-case, kebab-case (e.g., `src/data-loader.js`)
- Test files: `*.test.js` or `test_*.py` (one behavior per test case)

## Style

No formatter or linter is configured. Until one is added, use consistent indentation within each file type and keep names descriptive. When a formatter is added, record its exact run command here.

## Commits

Short, imperative, present-tense subjects. No trailing punctuation. PRs include a short summary and setup notes; screenshots only for visual/UI changes.

## Agent Guidance

Before editing any file, verify it exists and avoid overwriting existing work unless explicitly asked.
