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
| `.claude/skills/freeze-project/` | Steps to [freeze a project](#freeze-a-project) and to learn from it |
| `.claude/skills/refine-requirements/` | Steps to settle the concept and [refine requirements](#refine-requirements), with nine indicators that are the same in every project |
| `.claude/skills/track-work/` | Rules to [record work in issues](#track-work-in-issues) |
| `.github/ISSUE_TEMPLATE/`, `.github/pull_request_template.md` | Forms for issues and pull requests, in Japanese with short English descriptions |
| `.github/dependabot.yml` | Proposes updates once a month |
| `.github/workflows/inspection.yml`, `.github/inspection.md` | Creates an issue for the monthly inspection, in Japanese |
| `.github/release-checklist.md` | List for the issue with the [checks before a release](rules.md#checklist-before-a-release), in Japanese |
| `.github/workflows/user-todo.yml` | Reminds the user once a week of what only a person can do, in Japanese |
| `.github/workflows/docs.yml`, `scripts/check_docs.py` | Check that both languages have the same structure, and that links and named sections exist |
| `SECURITY.md` | How to report a vulnerability |
| `docs/` | Documents in English, with the [rules of development and maintenance](rules.md) |
| `docs/ja/` | Japanese translations, with the same subfolders and file names |
| `scripts/setup.sh`, `scripts/setup.ps1` | Installers for the [development tools](tools.md) |
| `scripts/setup_github.py`, `.github/repository-settings.json`, `.github/rulesets/` | Make the [settings on GitHub](rules.md#8-settings-on-github) that a template does not copy |
| `.editorconfig`, `.gitattributes`, `.gitignore` | Language-independent defaults |

## Create a repository

If you maintain the template, first turn on **Settings > General > Template repository**. Then do these steps in this order:

1. **Create it from the template.** A new repository is [public](rules.md#public-or-private). On GitHub, select **Use this template** > **Create a new repository**, and clone the result. With GitHub CLI, copy the files yourself, in Bash (on Windows, Git Bash):

   ```sh
   gh repo create <new-repo> --public --hash-algorithm sha256 --clone
   git clone --depth 1 https://github.com/<owner>/AgentDevelopment template-copy
   git -C template-copy archive HEAD | tar -x -C <new-repo>
   cd <new-repo>
   git add --all
   git add --chmod=+x scripts/setup.sh
   git commit -m "Initial commit from the template"
   git push -u origin HEAD:main
   ```

   Do not use `gh repo create --template`. This template stores its commits with SHA-256, and a repository that GitHub makes with SHA-1 stays empty. If a new repository has no files after a minute, it does not help to wait: clone it, and go on from the second command.

2. **Run the script for the settings once,** in the folder of the new repository. Look at `.github/repository-settings.json` and `.github/rulesets/` first. The script makes the [settings on GitHub](rules.md#8-settings-on-github), the rulesets that [protect `main`](rules.md#protection-of-main), and the labels, which do not come with a template. The ruleset for `main` requires the check `Documents`: if you are going to delete `.github/workflows/docs.yml`, take the check out of `.github/rulesets/main.json` first.

   ```sh
   python3 scripts/setup_github.py
   ```

3. **Hand over to the session of the new repository.** Open a session of the agent in its folder, and ask it to go through the checklist below. From here on, only [that session](rules.md#one-session-for-each-repository) writes there.

## Checklist for a new repository

- [ ] Fill in `README.md` and `README.ja.md`.
- [ ] Fill in the project summary and commands in `AGENTS.md`, and the documents that are in one language only.
- [ ] Settle the concept with the agent, and look at one whole sample, before anything is built. Then write the first requirements in `docs/requirements.md`. Ask the agent to follow the skill `refine-requirements`. If the project needs no requirements, take `refine-requirements` out of the rule about the skills in `AGENTS.md`, and delete the two rows about requirements in `docs/rules.md` and its translation. Keep the skill: the rule about the concept and the skill `freeze-project` use its step 0.
- [ ] Check that **Issues** is on in the settings of the repository. If the project does not use issues, delete `.github/ISSUE_TEMPLATE/`, the skill `track-work`, and its part of the rule about the skills in `AGENTS.md`.
- [ ] `AGENTS.md` tells the agent to bring new rules of work back to `sa-kei728/AgentDevelopment`. If your template is another repository, change the name. If you have none, delete the rule.
- [ ] In `docs/rules.md`, replace `COMMIT` under "Rules from the template" with the newest commit of the template, so that agents can find what is new later. Without a template, delete that section and its rule in `AGENTS.md`.
- [ ] Read `docs/rules.md`, and change it to fit the project.
- [ ] Check with `python3 scripts/setup_github.py --check` that the settings of step 2 above are in place, before the first pull request is merged.
- [ ] Ask for the [registration with the Agent Dispatcher](rules.md#registration-with-the-dispatcher), as soon as the commands that build and test the project exist. If you do not use the Dispatcher, delete the three sections about it in `docs/rules.md`, their rows in its table, and the rule in `AGENTS.md` that asks whether it watches.
- [ ] Add the package managers of the project to `.github/dependabot.yml`.
- [ ] Try the monthly inspection with `gh workflow run inspection.yml`. If you do not want it, delete `.github/workflows/inspection.yml`, `.github/inspection.md`, and their rules in `AGENTS.md` and `docs/rules.md`.
- [ ] Look at the day and the time of the weekly reminder in `.github/workflows/user-todo.yml`. If you do not want it, delete the file and its paragraph in `docs/rules.md`.
- [ ] Change `.github/release-checklist.md` to fit the project. If the project has no releases, delete it, its part in `docs/rules.md`, and its rule in `AGENTS.md`.
- [ ] Add a `LICENSE` file if you need one. The template does not include one.
- [ ] Add ignore rules for your language to `.gitignore`.
- [ ] Decide whether to keep pstack. To remove it, see [harness.md](harness.md#remove).
- [ ] If the project is not bilingual, delete `README.ja.md` and `docs/ja/`, the links to them, and the translation rules in `AGENTS.md`.
- [ ] Delete `docs/template-usage.md`, `docs/ja/template-usage.md`, and the README links to them.

## Bring rules to existing projects

Projects ask for a rule with an issue here, and the session of the template writes it. It merges the pull request without a question when the account of the user wrote the issue, the issue says that the user asked for the rule, the change brings in nothing else, the whole difference was read, and all checks have passed. It asks the user before any other merge that changes what a rule means.

The text of each such pull request says in a few lines what a project has to change, so that its session finds the places without comparing whole files.

A rule goes into the template once. Every project that has the section [Rules from the template](rules.md#rules-from-the-template) then takes it in by itself. Do not keep a list of projects here: it gets old, and it would show the names of private repositories.

Do not wait for them to look. Right after the merge of a change of a rule, the session of the template tells the session of every such project that it can reach: the commit, the pull request, and what to change. The message asks them to take it in up to the merge, [without a question to the user](rules.md#rules-from-the-template). Sessions that are not running find the change when they start.

A project made before that section existed never looks. When you change a rule in the template, list the projects that use it:

```sh
gh api graphql --paginate -f query='query($endCursor: String) { viewer { repositories(first: 100, after: $endCursor, ownerAffiliations: OWNER, isArchived: false) {
  pageInfo { hasNextPage endCursor }
  nodes { nameWithOwner createdAt templateRepository { nameWithOwner }
    agents: object(expression: "HEAD:AGENTS.md") { ... on Blob { text } }
    rules: object(expression: "HEAD:docs/rules.md") { ... on Blob { text } } } } } }' \
  --jq '"sa-kei728/AgentDevelopment" as $t | .data.viewer.repositories.nodes[]
    | select(.nameWithOwner != $t)
    | select(.templateRepository.nameWithOwner == $t or ((.agents.text // "") | contains($t)))
    | [.nameWithOwner, .createdAt, (if (.rules.text // "") | contains($t + "/compare/") then "takes in" else "MISSING" end)] | @tsv'
```

It finds your repositories that GitHub links to the template, and those whose `AGENTS.md` names it. For each one marked `MISSING`, look for an open issue about it, and create a `Task` there if there is none: add the section and its rule in `AGENTS.md`. As `COMMIT`, write the newest commit of the template at the time the project was created, so that nothing in between is lost:

```sh
gh api "repos/sa-kei728/AgentDevelopment/commits?sha=main&until=CREATED_AT&per_page=1" --jq '.[0].sha'
```

A project made before the script for the [settings](rules.md#8-settings-on-github) existed can get them from a clone of the template. Compare first:

```sh
python3 scripts/setup_github.py --repo OWNER/NAME --check
```

## Refine requirements

Before the first requirement, the agent settles seven points of the concept with you: people, value, good and bad examples, the field, the material, the judge, and the largest risk. It then shows you one whole result, made by hand from real input. The indicators below cannot replace this: they can all be full while the concept is wrong.

The skill [`refine-requirements`](../.claude/skills/refine-requirements/SKILL.md) tells the agent how to write requirements, how to look for gaps and contradictions, and how to count nine indicators:

1. Requirements with a reason
2. Requirements with only one demand
3. Requirements that pass or fail without an opinion
4. Requirements of finished features that acceptance conditions check completely
5. Acceptance conditions that a passing test names
6. Provisional numbers that name where they will be decided
7. Quality characteristics of ISO/IEC 25010:2023 with a requirement, or a reason for none
8. Failure cases of each interface with an answer
9. Open contradictions

Do not change how an indicator is counted in one project only. The results could no longer be compared. Change the skill in this template. Each project then takes the change in by itself, as [Rules from the template](rules.md#rules-from-the-template) says.

[runtime-inspector-for-zephyr](https://github.com/sa-kei728/runtime-inspector-for-zephyr/blob/main/docs/requirements.md) is an example (in Japanese). It also has a script that checks some of the indicators.

When all open work waits for something outside the project, such as a delivery, the agent also reviews the requirements and proposes what could be built in the meantime. You choose, and nothing is built before that.

## Freeze a project

When you stop a project, the agent follows the skill [`freeze-project`](../.claude/skills/freeze-project/SKILL.md). It stops the work, the monthly inspection, and the pull requests of Dependabot, says so in the repository, looks back on the course, writes down what has to be clear before the project or a similar one goes on, and brings the general lessons to this template. Only you end a freeze.

## Track work in issues

People use the forms, and agents follow the skill [`track-work`](../.claude/skills/track-work/SKILL.md). Both ask for the same sections, so change them together.

| Type | For | Main sections |
|---|---|---|
| Bug | Something does not work as documented | What happened, what you expected, steps, environment |
| Feature | New or changed behaviour | Work items, requirements, acceptance criteria |
| Task | Work that came up and is left for later | What to do, why, when it is done |

GitHub sets the type from the form. The types exist in every organization and personal account.

## Language policy

English is the source of truth. Japanese readers can start from `README.ja.md` and find everything else in `docs/ja/`. Update both languages in the same change. This includes subfolders: the translation of `docs/interfaces/cli.md` is `docs/ja/interfaces/cli.md`. Documents that only the project itself reads, such as its decisions, can be in one language. Name them in `AGENTS.md`.
