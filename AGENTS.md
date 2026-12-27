# Agent Instructions

<!-- Keep this file short. Add a rule only when the agent gets something wrong without it. -->

## Project

<!-- One or two sentences: what this project is, and the main technologies. -->

## Commands

<!-- Fill in the exact commands. Remove the ones that do not apply. -->

- Setup:
- Build:
- Test:
- Lint and format:

## Working rules

- Keep each change small and limited to the request.
- Before you add or change a requirement, and when you review the requirements, follow `.claude/skills/refine-requirements/SKILL.md`. Keep the nine indicators in `docs/requirements.md` up to date.
- Record each bug, feature, and piece of work that you leave for later as a GitHub issue with the type `Bug`, `Feature`, or `Task`, as `.claude/skills/track-work/SKILL.md` says.
- Use the sections of `.github/pull_request_template.md` for every pull request.
- Run the relevant checks before reporting that work is done. If something was not checked, say so.
- Never commit secrets, credentials, or personal data.

## Documentation

- English is the source of truth: `README.md` and `docs/*.md`.
- Japanese translations are `README.ja.md` and `docs/ja/*.md`, with the same file names as the English documents.
- When you change a document, update its translation in the same change.
- For Japanese readers, start from `README.ja.md` and `docs/ja/`.
- This file is English only.
