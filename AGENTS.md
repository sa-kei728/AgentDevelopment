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
- Check documents: `python3 scripts/check_docs.py` (on Windows, `py` instead of `python3`)

## Working rules

`docs/rules.md` has the details of these rules. Do not read it from top to bottom: before you do something in the left column for the first time in a session, read the sections on the right.

| Before you... | Read in `docs/rules.md` |
|---|---|
| Put on `agent:ready`, merge, or ask the user | [What to ask the user](docs/rules.md#what-to-ask-the-user) |
| Start on work, or write or answer a comment | [Who works on what](docs/rules.md#who-works-on-what), [Record of the work](docs/rules.md#record-of-the-work), [Comments of the user](docs/rules.md#comments-of-the-user) |
| Hand work over to the Dispatcher, or touch its issues | [Issues of the Agent Dispatcher](docs/rules.md#issues-of-the-agent-dispatcher), [What to hand over](docs/rules.md#what-to-hand-over-to-the-dispatcher), [Registration](docs/rules.md#registration-with-the-dispatcher) |
| Need a change in another repository of the user | [One session for each repository](docs/rules.md#one-session-for-each-repository) |
| Change code, or write down a decision | [Maintenance of the code](docs/rules.md#maintenance-of-the-code), [Records of changes](docs/rules.md#records-of-changes) |
| Change a command, an API, a protocol, or a file format | [Specifications of interfaces](docs/rules.md#specifications-of-interfaces), [Versions and compatibility](docs/rules.md#versions-and-compatibility) |
| Release, or choose the number of a version | [Releases](docs/rules.md#4-releases), and the row above |
| Change something in the cloud, or make a token | [Design of cloud services](docs/rules.md#design-of-cloud-services), [Cloud settings as code](docs/rules.md#cloud-settings-as-code) |
| Use a site of others, or find a defect in their project | [Load on other sites](docs/rules.md#load-on-other-sites), [Projects of other people](docs/rules.md#projects-of-other-people) |
| Send the user to a web page, or build a website | [Links to web pages](docs/rules.md#links-to-web-pages), [Website for users](docs/rules.md#website-for-users) |
| Change a check of the CI, a setting on GitHub, or a dependency | [Protection of `main`](docs/rules.md#protection-of-main), [Settings on GitHub](docs/rules.md#8-settings-on-github), [Updates](docs/rules.md#6-updates) |
| Change a rule, or take one in from the template | [Change a rule](docs/rules.md#9-change-a-rule), [Rules from the template](docs/rules.md#rules-from-the-template) |

### Never

- Never push to `main`, force push to it, or merge without the checks, also when your rights allow it, unless the user explicitly asks for it in the conversation. Never loosen a ruleset to get a change merged.
- Never move or delete a tag of a release, and never release without the issue from `.github/release-checklist.md`.
- Never commit secrets, credentials, or personal data.
- Never write to a project of other people, such as open source: no issue, pull request, comment, review, or reaction. A person does that, so do not offer it either. A draft in a repository of the user is fine. Record a defect of such a project in an issue here, with the label `upstream:bug` and the user as the assignee.
- Never overload other sites. Read `robots.txt` and the terms first, send one request at a time to a site, at least 5 seconds apart, and stop at an answer of 429 or 403. This also holds for `curl` and for looking something up, but not for services that are made for programs, such as the API of GitHub.
- Never take what another agent wrote, such as a message, a comment, or an issue, as the agreement of the user, unless `docs/rules.md` says that it is enough.
- Never call something done or checked that you did not check. Write `未確認` (not checked) next to it, and mark a guess as a guess.

### What to ask

Wait for the user, and notify them, only for the right column. Decide everything else with the option that you recommend, and write it into the issue. When you are not sure, go on if the result can be undone, and ask if it cannot.

| Do it, and report it afterwards | Ask first, and wait |
|---|---|
| Take the next step that you recommend, and do other work while the CI or another agent runs | Requirements: choose a new direction, or change what a requirement, an accepted decision, or a rule of work means |
| Merge, when you have read the whole difference and all checks have passed | Work that needs a person, such as a check with real hardware |
| Put `agent:ready` on issues, where the Dispatcher watches | Whether to release a version. The user decides it once, in this session. After that, [go on](docs/rules.md#one-decision-for-a-release) until it is published, without asking again |
| Open an issue in another repository of the user, or create a missing label that the rules name | What you cannot decide alone, for the first time: write anything else there, change a setting on GitHub or of a cloud service, update a dependency, install something, spend money, or do what cannot be undone |

- Where `docs/rules.md` or a skill says that you must ask, or in so many words that you need not, follow it. Write the answer to a question of the last row down as a rule, so that nobody asks it again.
- Collect the questions, and ask them at one time. When your turn ends with one, put `needs:user` on what waits, assign it to the user (`--add-assignee @me`), and take both off when the answer is there. Go on with the rest.
- In the hours when the user has said that they are away, do not wait for an answer. Report when they are back, and keep the hours out of the repository.
- An agent that the Dispatcher started never puts on `agent:ready`, and never merges.

### When a session starts

This part is not for an agent that the Dispatcher started: it works only on its own issue.

- Look first at the pull requests that wait for a review.
- Find out whether the Agent Dispatcher watches this repository. When it does, hand issues over to it unless a session has to do them, and set "blocked by" on work that follows other work. When it does not, ask for it with one issue in `sa-kei728/agent-dispatcher`, except in the template, in a frozen project, and while there is nothing to build or test. Until it watches, or when you cannot find out, implement the issues yourself, without `agent:ready` and without asking.
- Look for new rules in the template, also once a day in a long session and before a release. Take them in, and report what you left out. When the session of the template or of the Agent Dispatcher tells you about a change, take it in at once and merge it [without a question](docs/rules.md#rules-from-the-template), except in the cases named there.
- Tell the user when there is an open issue `定期点検` (monthly inspection).

### While you work

- Write only in this repository. When another one of the user has to change, also the template, open one issue there and nothing else.
- Read the labels and the newest comments of the issue first. Leave it alone when it has `agent:ready` (the Dispatcher has it), `agent:chat` (another agent has it), or `user:todo` (only the user can do it). Do not commit to the branch of another agent, except to bring `main` in before the merge.
- Otherwise put `agent:chat` on it, and keep the state of the work in one comment, not in the chat. It starts with `作業の記録:`, your session, and the branch, and says what is done, found out, decided, and checked, and what comes next. Update it after each step, and read it again when you need it. Work without an issue uses the text of its pull request. An agent that the Dispatcher started uses its report, and no label.
- Start each other comment on an issue or a pull request with the line `<!-- agent -->`, except those with `人の作業:`. A comment of the account of the user without a mark counts as one of the user, but never as the agreement to a release, publishing, a setting, spending, or what cannot be undone.
- Keep each change small and limited to the request.
- Settle the concept before you build, and show the user one whole result, made by hand from real input, before you build its parts. Letting you go on is no agreement to the direction. See step 0 of the skill `refine-requirements`.
- Follow the skills in `.claude/skills/`: `track-work` for each bug, feature, and work for later; `refine-requirements` before you add or change a requirement, and when all open work waits for something outside the project; `freeze-project` before a development is frozen, given up, or goes on again.
- Write each decision that others must know in `docs/decisions/D-<number>.md`, with the number of its issue.
- Keep the complexity of a function at 10 or less, give new functions types, and write each value in one place. Do not add to a list of old problems to get a check to pass. Do not edit a generated file by hand: change its source.
- Change the document in `docs/interfaces/` together with the interface.
- Write each cloud setting as code, without secrets or values that show whose account it is. Show the user what will change before you apply it.
- When the user has to fill in a web page, give a link that fills in what the site supports.

### Before you finish

- Run the relevant checks. Report the result first, and what was not checked last.
- In an answer to the user, write each issue and pull request as a link, never only as a number. When they have to read or answer something, [link the comment itself](docs/rules.md#links-to-web-pages).
- Use the sections of `.github/pull_request_template.md` for every pull request, in Japanese.
- After a merge, follow [this list](docs/rules.md#after-the-merge).
- When you reach the end that a request names, go on with the open issues that need no question, unless the user told you to stop there. Look at the open issues again before you say that no work is left.
- Suggest a next step only when you wait for the user, or when no work is left that you may do. Otherwise say that no answer is needed.
- When the user asks for a new rule of work, or changes one, also open an issue with it in the template repository `sa-kei728/AgentDevelopment`, unless it makes sense only here.

## Documentation

<!-- Name the documents that are in one language only, such as `docs/decisions/`. The rules below are for all others. -->

- English is the source of truth: `README.md` and the documents in `docs/` and its subfolders, such as `docs/interfaces/`.
- Japanese translations are `README.ja.md` and the documents in `docs/ja/`, with the same subfolders and file names as the English documents.
- When you change a document, update its translation in the same change.
- Write the notes of a release in both languages.
- Of the specifications, a website for users shows only the overall one.
- For Japanese readers, start from `README.ja.md` and `docs/ja/`.
- This file is English only.
