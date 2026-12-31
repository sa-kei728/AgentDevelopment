---
name: track-work
description: Records bugs, features, and tasks as GitHub issues with a type, and connects them to pull requests. Use when you find a bug, also one that you fix at once, a test that fails now and then, or a wrong document; before you plan or start a feature; when work comes up that you will not do now; and before you open or merge a pull request. Also when the user asks to create, sort, or close issues.
---

# Track work in issues

What is only in a chat or in the head of somebody gets lost. An issue is the one place where people and agents see what is open.

## Which type

| Type | When | Sections of the issue |
|---|---|---|
| `Bug` | Something does not do what its specification or document says, or a test fails without a change that explains it | 起きたこと, 期待した動作, 再現手順, 環境, 影響と回避策 |
| `Feature` | New behaviour, or a change of behaviour | 目的, 対応事項, 機能に紐づく要求, Acceptance Criteria, 対象外と未決事項 |
| `Task` | Work that came up on the way and is not done now, without new behaviour | やること, 理由ときっかけ, 完了の条件, いつまでに |

The forms in `.github/ISSUE_TEMPLATE/` have the same sections for people. When you change one, change the other.

## Rules

1. **Look first.** Search open and closed issues for the same thing. Add a comment instead of a second issue.
2. **Bug:** create the issue when you find it, before you fix it. Do the same when you can fix it at once, so that it is on record. A mistake in work that is not merged yet needs no issue. Write what you observed, and mark what you only suspect. The fix has a test that fails without it. A defect in a project of other people gets the label `upstream:bug` and the user as the assignee, as `docs/rules.md` says under "Projects of other people".
3. **Feature:** create the issue before the implementation. If the project has a document of requirements, name their IDs. Each requirement needs at least one acceptance criterion, and each criterion can be judged without an opinion. If the project has specifications, they are the source of truth: once the specification is merged, the issue links to it and repeats only the IDs of the conditions.
4. **Task:** create it as soon as you decide not to do something now. If it belongs to a feature, make it a sub-issue of that feature. If only a person can do it, add the label `user:todo` and its comment, as `docs/rules.md` says under "Who works on what".
5. **Never write** passwords, tokens, personal data, home folders, or internal addresses. Issues of a public repository are public, and stay in e-mails after you delete them. Report a security problem to the user, and not in a public issue.
6. **Pull request:** `.github/pull_request_template.md` has the sections. Write `Closes #1` for an issue that is done with the merge, and `Refs #1` for a part of it.
7. **Close** an issue when its criteria are met and checked, or with a comment that says why it will not be done. Do not tick a box that nobody checked. Before you close it, tick each criterion that was checked, and say in the comment why the others stay empty.

## Commands

Put the text in a file, with the sections of the table as `###` headings:

```sh
gh issue list --search "WORDS" --state all
gh issue create --type Bug --title "TITLE" --body-file FILE
gh issue create --type Task --parent 12 --title "TITLE" --body-file FILE
```

Types are part of GitHub, also for personal accounts, and need a recent GitHub CLI. If `gh` does not know `--type`, update it instead of using a label.
