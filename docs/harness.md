# Agent Harness

[日本語](ja/harness.md)

This template declares [pstack](https://github.com/cursor/plugins), a set of 60 skills and 2 subagents for AI-assisted engineering, as a Claude Code plugin. No pstack files are copied into the repository.

Use the plain agent by default. Turn to pstack when a task needs a more rigorous workflow.

## Install

Requires Claude Code 2.1.324 or later. Check with `claude --version` and update with `claude update`.

`.claude/settings.json` declares the plugin but does not download it. Run these once per clone, from the repository root:

```sh
claude plugin marketplace add cursor/plugins@3f7f415a493a0d5d42c8a178469f0146e8e7f6a1 --scope project
claude plugin install pstack@cursor-plugins --scope project
```

Then restart Claude Code. `claude plugin list` should show `pstack@cursor-plugins` as enabled.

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

pstack is pinned to a commit so that its instructions do not change without review. The current pin is version 0.15.51.

1. Review the changes in [cursor/plugins](https://github.com/cursor/plugins/commits/main/harness/pstack/claude-code) and choose a commit.
2. Run the following with the full 40-character SHA. The first command also updates the pin in `.claude/settings.json`.

   ```sh
   claude plugin marketplace add cursor/plugins@<commit-sha> --scope project
   claude plugin update pstack@cursor-plugins --scope project
   ```

3. Update the SHA and version in this document and its translation, then commit.

Claude Code keeps one copy of a marketplace per user. If several repositories on your computer pin different commits, the last one you added is used for later installs and updates.

## Remove

```sh
claude plugin uninstall pstack@cursor-plugins --scope project
claude plugin marketplace remove cursor-plugins --scope project
```

Check that `.claude/settings.json` no longer mentions `cursor-plugins`. Then delete this document, its translation, and the links to them.

## Why cursor/plugins

[backnotprop/pstack](https://github.com/backnotprop/pstack) is a mirror of the pstack in `cursor/plugins`. It has no Claude Code plugin manifest, so this template uses the original, which has a Claude Code build. The mirror also carries a few fixes of its own that are not included here. For other agents, see the mirror's README.

pstack is available under the MIT License.
