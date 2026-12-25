# Using This Template

[日本語](ja/template-usage.md)

This template provides a starting point for agent-driven development in any language or framework. Delete this file and its translation once your new repository is set up.

## What is included

| Path | Purpose |
|---|---|
| `README.md`, `README.ja.md` | README skeleton for your project |
| `AGENTS.md` | Instructions shared by all coding agents |
| `CLAUDE.md` | Makes Claude Code load `AGENTS.md` |
| `.claude/settings.json` | Declares the [pstack plugin](harness.md) and lets Claude Code read its files |
| `.claude/skills/pstack-auto/` | Lets Claude Code [pick a pstack skill](harness.md#use) for you |
| `docs/` | Documents in English |
| `docs/ja/` | Japanese translations, with the same file names |
| `scripts/` | Installers for the [development tools](tools.md) |
| `.editorconfig`, `.gitattributes`, `.gitignore` | Language-independent defaults |

## Create a repository

On GitHub, select **Use this template** > **Create a new repository**. With GitHub CLI:

```sh
gh repo create <new-repo> --template <owner>/AgentDevelopment --private --clone
```

If you maintain the template, first turn on **Settings > General > Template repository**.

## Checklist for a new repository

- [ ] Fill in `README.md` and `README.ja.md`.
- [ ] Fill in the project summary and commands in `AGENTS.md`.
- [ ] Add a `LICENSE` file if you need one. The template does not include one.
- [ ] Add ignore rules for your language to `.gitignore`.
- [ ] Decide whether to keep pstack. To remove it, see [harness.md](harness.md#remove).
- [ ] If the project is not bilingual, delete `README.ja.md` and `docs/ja/`, the links to them, and the translation rules in `AGENTS.md`.
- [ ] Delete `docs/template-usage.md`, `docs/ja/template-usage.md`, and the README links to them.

## Language policy

English is the source of truth. Japanese readers can start from `README.ja.md` and find everything else in `docs/ja/`. Update both languages in the same change.
