---
name: freeze-project
description: Stops the development of a project in an orderly way, looks back on it, and writes down what has to be clear before it or a similar project goes on. Use when the user wants to freeze, pause, or give up the development of a project, when the user says that its target or concept is wrong, and before a frozen project goes on again. Do not use it when only one issue or one feature waits.
---

# Freeze a project

A project that only stops leaves nothing behind for the next one. Follow the steps in order. Steps 1 and 2 come first and quickly, so that nobody goes on working. Steps 3 to 5 make sure that the next attempt starts better.

## 1. Stop the work

- Start nothing new. Finish or close what is half done, and tell the user which open pull requests remain.
- Pause the Agent Dispatcher for this repository if it runs there.
- Take the labels `agent:ready`, `agent:chat`, `needs:user`, and `user:todo` off the open issues, and the user as the assignee where `needs:user`, `user:todo`, or `upstream:bug` is, so that nothing asks the user for work. Leave `upstream:bug` on: it only says what the issue is about. Write down which issue had which label. Leave the issues open as a record.
- Switch off what goes on by itself, so that a frozen project makes no new work. The request to freeze covers these three settings:
  - the monthly inspection: `gh workflow disable inspection.yml`
  - the monthly updates of Dependabot: `open-pull-requests-limit: 0` for each entry in `.github/dependabot.yml`
  - the pull requests of Dependabot that fix a vulnerability: `gh api -X DELETE repos/{owner}/{repo}/automated-security-fixes`
- Leave the alerts of Dependabot on, so that a known vulnerability in public code is still seen. Tell the user so. The weekly reminder `user-todo.yml` can stay on: without the label `user:todo` it writes nothing. For other scheduled workflows, ask the user first.
- Correct `docs/rules.md` and its table of settings, and write into the decision of step 3 how to switch each of them on again.
- Do not delete or archive anything unless the user asks for it.

## 2. Say so in the repository

- Create an issue of the type `Task` for the freeze. It stays open until the project goes on, and holds the list of step 4.
- Put a notice with the date, the reason in one sentence, and a link to the issue at the top of the README, of the guide for users, and of `docs/requirements.md`, and in their translations. Say whether the current version can still be used.
- Add a section `Development is frozen` to `AGENTS.md`: what agents must not do meanwhile, and that only the user ends the freeze. During a freeze, agents do not propose new features, and do not take in rules from the template.

## 3. Look back

Write it into the decision about the freeze, `docs/decisions/D-<number>.md`. Take the facts from the records, such as the history, the issues, the pull requests, and the conversation. Do not write them from memory.

1. **Course:** what was built in which order, and how long it took until somebody saw a whole result for the first time. Use durations and counts. The times of day of the user are personal.
2. **What mattered:** the few viewpoints that decided how it went. For each one, write what happened, which sign was there early, and what to do next time. Go through the points of step 0 of `refine-requirements`, and look for others.
3. **Your own part:** what you did not ask, what you proposed instead, and which words of the user you took too lightly.
4. **What worked,** and what can be used again.

Keep facts and guesses apart. Do not blame a person. The user corrects what you got wrong, because only they know what they meant.

## 4. Say what has to be clear before it goes on

Make a table with the points of step 0 of [`refine-requirements`](../refine-requirements/SKILL.md). For each one, write when it counts as clear, what is known today, and what is missing. Add:

- **Who decides** that it goes on, and what they have to see for that.
- **When to give up for good:** which result of the first sample ends the project.
- **What stays:** which code, requirements, and issues are kept, and which are withdrawn.

Put the open points as a checklist into the issue of the freeze. A question that nobody can answer yet is a good entry. An invented answer is not.

## 5. Bring the lessons to the template

- Sort the lessons: those that fit every project, and those that make sense only here. The second kind stays in the decision.
- For each lesson of the first kind, find the step of a rule or a skill where the mistake would have been noticed, and change that step. Add a new rule only when there is no such step.
- Open an issue in the template repository, as `AGENTS.md` says. It needs no question. Do not name the project there.

## 6. Go on again

Only the user ends a freeze. A similar project starts here too: read the decision of the old one first.

1. Take in the rules that the template got in the meantime.
2. Settle the open points of step 4 with the user, and correct the concept.
3. Make one whole sample as step 0 of `refine-requirements` says, and let the judge look at it.
4. Only then review the requirements, sort the open issues, remove the notices of step 2 and the section `Development is frozen` in `AGENTS.md`, switch on again what step 1 switched off, resume the Agent Dispatcher if it was paused, and close the issue of the freeze.
