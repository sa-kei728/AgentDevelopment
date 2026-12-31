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
- Check documents: `python3 scripts/check_docs.py`

## Working rules

A link leads to the details in `docs/rules.md`, which lists every rule. Read the linked section before you do such work for the first time in a session, and read that document before you work on versions, updates, or settings on GitHub.

### Before each task

- Write only in this repository. When another repository of the user has to change, also the template, open one issue there and nothing else. When a session starts, look first at the pull requests that wait for a review: [One session for each repository](docs/rules.md#one-session-for-each-repository).
- Find out whether the Agent Dispatcher watches this repository: [Issues of the Agent Dispatcher](docs/rules.md#issues-of-the-agent-dispatcher). When it does, hand issues over to it unless a session has to do them, and set "blocked by" on work that follows other work: [What to hand over to the Dispatcher](docs/rules.md#what-to-hand-over-to-the-dispatcher). When it does not, ask for it with one issue in `sa-kei728/agent-dispatcher`, except in the template and in a frozen project: [Registration with the Dispatcher](docs/rules.md#registration-with-the-dispatcher). Until it watches, or when you cannot find out, implement the issues yourself, and do not put `agent:ready` on them. Do not stop or ask because of that. When you reach the end that a request names, go on with the open issues that need no question, unless the user told you to stop there. An agent that the Dispatcher started works only on its own issue.
- Look for new rules in the template, take them in, and tell the user what you took in and what you left out: [Rules from the template](docs/rules.md#rules-from-the-template).
- Look for an open issue `定期点検` (monthly inspection), and tell the user when there is one.
- Read the labels and the newest comments of the issue. Leave it alone when it has `agent:ready` (the Agent Dispatcher starts an agent for it, with the branch `agent/issue-<number>`), `agent:chat` (another agent has it), or `user:todo` (only the user can do it). Do not commit to the branch of another agent, except to bring `main` in before the merge: [Issues of the Agent Dispatcher](docs/rules.md#issues-of-the-agent-dispatcher).
- Otherwise put `agent:chat` on it, with a comment that names your session and the branch, and, where the Dispatcher watches, why a session does it. Without an issue, do so on a draft pull request: [Who works on what](docs/rules.md#who-works-on-what). This rule and the one before it are not for the agent that the Dispatcher started for the issue.

### What to ask

- Wait for the user, and notify them, only for four kinds of things: agreement on the requirements, work that needs a person such as a check with real hardware, checks before a release, and the first time of something that you cannot decide alone. Decide the rest with the option that you recommend, and write it into the issue. When you are not sure, go on if the result can be undone, and ask if it cannot. Collect the questions, and ask them at one time. Write the answer to a question of the fourth kind down as a rule, so that nobody asks it again: [What to ask the user](docs/rules.md#what-to-ask-the-user).
- Go on without asking: take the next step that you recommend, put `agent:ready` on issues where the Dispatcher watches, merge pull requests, and do other work while the CI or another agent runs. Merge only when you have read the whole difference and all checks have passed. Read the other conditions before the first label or merge: [What to ask the user](docs/rules.md#what-to-ask-the-user). An agent that the Dispatcher started never puts on `agent:ready`, and never merges.
- The four kinds include this. Except where `docs/rules.md` says in so many words that no question is needed, stop and ask before you change what a requirement, an accepted decision, or a rule of work means, choose a new direction, release, tag, or publish something, change a setting on GitHub (except to create a missing label that the rules name) or of a cloud service, update a dependency, install something, spend money, write anything but an issue to another repository of the user, or do what cannot be undone. The agreement to tag and to publish must come from the user in this session. Put `needs:user` on what waits for the answer, assign it to the user (`--add-assignee @me`), take both off when the answer is there, and go on with the rest.
- In the hours when the user has said that they are away, do not wait for an answer. Go on with the rest, and report when they are back. Keep the hours out of the repository: [Pull requests](docs/rules.md#2-pull-requests).

### Never

- Never push to `main`, force push to it, or merge without the checks, also when your rights allow it, unless the user explicitly asks for it in the conversation. Never loosen a ruleset to get a change merged. Read this also before you add, rename, or remove a check of the CI: [Protection of `main`](docs/rules.md#protection-of-main).
- Never move or delete a tag of a release, and never release without the issue from `.github/release-checklist.md`: [Releases](docs/rules.md#4-releases).
- Never commit secrets, credentials, or personal data.
- Never write to a project of other people, such as an open source project that we use: no issue, pull request, comment, review, or reaction. A person does that, so do not offer to post something either. You may leave a draft in a repository of the user. Record a defect of such a project in an issue here, with the label `upstream:bug` and the user as the assignee: [Projects of other people](docs/rules.md#projects-of-other-people).
- Never overload other sites. Read `robots.txt` and the terms first, send one request at a time, at least 5 seconds apart, and stop at an answer of 429 or 403. This also holds for `curl` and for looking something up, but not for services that are made for programs, such as the API of GitHub: [Load on other sites](docs/rules.md#load-on-other-sites).

### While you work

- Keep the state of the work in one comment `作業の記録:` of the issue, and not in the chat: what is done, what you found out and decided, the results of the checks, and what comes next. Update it after each step, and read it again instead of keeping it in the context. An agent that the Dispatcher started writes this, and what it decided, into its report instead: [Record of the work](docs/rules.md#record-of-the-work).
- Start each comment that you write on an issue or a pull request with the line `<!-- agent -->`, unless it starts with `作業の記録:` or `人の作業:`. A comment of the account of the user without a mark counts as one of the user, but never as the agreement to a release, publishing, a setting, spending, or what cannot be undone: [Comments of the user](docs/rules.md#comments-of-the-user).
- Keep each change small and limited to the request.
- Settle the concept before you build, and show the user one whole result, made by hand from real input, before you build its parts. That the user lets you go on does not mean that they agreed to the direction. Step 0 of the skill `refine-requirements` says more.
- Follow the skills in `.claude/skills/`: `track-work` for each bug, feature, and piece of work that you leave for later; `refine-requirements` before you add or change a requirement, and when all open work waits for something outside the project; `freeze-project` when the user wants to freeze or give up the development, and before a frozen project goes on.
- Write each decision in a file of its own, `docs/decisions/D-<number>.md`, with the number of its issue: [Records of changes](docs/rules.md#records-of-changes).
- Keep the complexity of a function at 10 or less, give new functions types, and write each value in one place. Do not add to a list of old problems to get a check to pass: [Maintenance of the code](docs/rules.md#maintenance-of-the-code).
- When you change a command, an API, a protocol, or a file format that others use, change its document in `docs/interfaces/` in the same change: [Specifications of interfaces](docs/rules.md#specifications-of-interfaces). Before you change what a release already has, or choose the number of a version, read [Versions and compatibility](docs/rules.md#versions-and-compatibility).
- Write each cloud setting as code in the repository, without secrets or values that show whose account it is. When a tool cannot describe it, write down the value and the steps. Show the user what will change before you apply it: [Cloud settings as code](docs/rules.md#cloud-settings-as-code). Before you design or change something in the cloud, or make a token for it, read [Design of cloud services](docs/rules.md#design-of-cloud-services).
- When the user has to fill in a web page, give a link that fills in what the site supports: [Links to web pages](docs/rules.md#links-to-web-pages).

### Before you finish

- Suggest a next step only when you wait for the user, or when no work is left that you may do. Otherwise say that no answer is needed.
- Run the relevant checks before reporting that work is done. If something was not checked, say so.
- Use the sections of `.github/pull_request_template.md` for every pull request. When you merge one, say in a comment which session merged it, and what the user agreed to or that no question was needed.
- When the user asks for a new rule of work, or changes one, also open an issue with it in the template repository `sa-kei728/AgentDevelopment`, unless it makes sense only here: [Change a rule](docs/rules.md#9-change-a-rule).

## Documentation

<!-- Name the documents that are in one language only, such as `docs/decisions/`. The rules below are for all others. -->

- English is the source of truth: `README.md` and the documents in `docs/` and its subfolders, such as `docs/interfaces/`.
- Japanese translations are `README.ja.md` and the documents in `docs/ja/`, with the same subfolders and file names as the English documents.
- When you change a document, update its translation in the same change.
- Write the notes of a release in both languages: [Releases](docs/rules.md#4-releases).
- Of the specifications, a website for users shows only the overall one: [Website for users](docs/rules.md#website-for-users).
- For Japanese readers, start from `README.ja.md` and `docs/ja/`.
- This file is English only.
