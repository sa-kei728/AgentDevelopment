# Agent Harness

[日本語](ja/harness.md)

This template declares [pstack-jp](https://github.com/sa-kei728/pstack-jp), the Japanese edition of pstack, as a Claude Code plugin. pstack is a set of 60 skills and 2 subagents for AI-assisted engineering. The skill names and commands are in English, and the instructions are in Japanese. No pstack files are copied into the repository.

Use the plain agent by default. Turn to pstack when a task needs a more rigorous workflow.

## Install

Requires Claude Code 2.1.324 or later. Check with `claude --version` and update with `claude update`.

`.claude/settings.json` declares the plugin but does not download it. Run these once per clone, from the repository root:

```sh
claude plugin marketplace add sa-kei728/pstack-jp@749a6f2844726431f293a8abccbc5d7fb69c29c5 --scope project
claude plugin install pstack@pstack-jp --scope project
```

Then restart Claude Code. `claude plugin list` should show `pstack@pstack-jp` as enabled.

If you already added `pstack-jp` to your user settings without a pin, the first command fails because the sources differ. Skip it and run only the second one. You then get the version from your user settings, not the pinned one.

## Use

| Command | Purpose |
|---|---|
| `/pstack:poteto-help` | Ask which skill fits your task. Start here. |
| `/pstack:poteto-mode` | Work on a non-trivial task with the full pstack workflow |
| `/pstack:setup-pstack` | Choose which model each role uses |

- pstack can run several subagents for one task, which uses more tokens than the plain agent.
- `setup-pstack` writes to `~/.claude/rules/pstack-models.md`. That file is personal, applies to all your projects, and is not shared through this repository.
- Some skills depend on Cursor features and do not fully work in Claude Code.

## Update

pstack is pinned to a commit so that its instructions do not change without review. The current pin is `749a6f2`, which is based on pstack 0.15.51.

1. Review the changes in [pstack-jp](https://github.com/sa-kei728/pstack-jp/commits/main) and choose a commit.
2. Run the following with the full 40-character SHA. The first command also updates the pin in `.claude/settings.json`.

   ```sh
   claude plugin marketplace add sa-kei728/pstack-jp@<commit-sha> --scope project
   claude plugin update pstack@pstack-jp --scope project
   ```

3. Update the SHA and the pstack version in this document and its translation, then commit.

Claude Code keeps one copy of a marketplace per user. If several repositories on your computer pin different commits, the last one you added is used for later installs and updates.

## Remove

```sh
claude plugin uninstall pstack@pstack-jp --scope project
claude plugin marketplace remove pstack-jp --scope project
```

Check that `.claude/settings.json` no longer mentions `pstack-jp`. Then delete this document, its translation, and the links to them.

## Why pstack-jp

The original pstack is published in English in [cursor/plugins](https://github.com/cursor/plugins). [backnotprop/pstack](https://github.com/backnotprop/pstack) mirrors it and makes it work in more agents, and pstack-jp translates that mirror into Japanese. pstack-jp takes in the mirror's changes every week, but the pin above keeps them out of this template until you update it.

To use the English original instead, follow [Remove](#remove) up to the check of `.claude/settings.json`, then add `cursor/plugins` and install `pstack@cursor-plugins` in the same way. Do not enable both, because they share the name `pstack`.

pstack is available under the MIT License.
