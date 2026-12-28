---
name: refine-requirements
description: Settles the concept of a project before anything is built, finds gaps, vague wording, and contradictions in requirements and specifications, and scores them with nine indicators that are the same in every project. Use when a new project or product is discussed, when you write the first requirements of a project, when the user is not happy with the result as a whole, when you add or change a requirement, after a few features are finished, before a release, when all open work waits for something outside the project, and when the user asks whether requirements are complete, clear, or good enough. It also applies when the user asks for a requirements review or for requirements engineering methods.
---

# Refine requirements

A gap in the requirements is cheap to close before the code exists. Follow the steps in order, then report the nine indicators. The indicators are counted in the same way in every project, so that results can be compared over time and between projects.

If the project has no requirements document yet, create `docs/requirements.md` with the form in step 2. Write in the language of the project's specifications.

## 0. Settle the concept

Steps 1 to 6 check how requirements are written. They do not notice when the whole idea is wrong: a project can fill all nine indicators and still make something that nobody wants. So settle the concept first. Do this for a new project, when the user is not happy with the result as a whole, and before a [frozen project](../freeze-project/SKILL.md) goes on. A project that was under way before this step existed writes the section at its next review of the requirements: take what its documents already say, and ask the user about the rest. Its work does not wait for that.

Put a section about the concept at the top of `docs/requirements.md`, with these seven points. For each one, write the answer and what it is based on.

| No. | Point | It is settled when you can say |
|---|---|---|
| 1 | People | who uses it, and who receives the result. These are often not the same |
| 2 | Value | what these people gain from it, what they do today instead, and why that is not enough |
| 3 | Good and bad | two or three existing examples that the user calls good, one that they call bad, and why |
| 4 | Field | what counts as important in this field, from which source, and that the user agrees |
| 5 | Material | that the real input holds enough to reach the value, because somebody looked at it |
| 6 | Judge | who decides whether the result is good, by looking at what, and when |
| 7 | Largest risk | which assumption ends the project if it is wrong, and the cheapest way to test it |

- **Ask about these points first,** before formats, tools, and names. When the user says that they cannot name the requirements yet, that is the reason for this step. It is not permission to choose for them.
- **An assumption stays marked as one.** A point is settled when the user said it in their own words, or when a test showed it. An option that you recommended and the user picked is an assumption. So is a point that you could not look at, such as examples that you cannot open.
- **Show the whole before you build the parts.** Make one whole result from real input, by hand or with throwaway scripts, and show it to the judge. Until they accept it, build only what this sample needs. If the result is not something to look at, walk through one real use from start to end instead.
- **Go back to this step** when the user talks about the whole ("boring", "not what I meant"), when they correct the same direction for the second time, or when they add something that changes the purpose. Do not answer with a change of a detail.
- **Propose the open point as the next step,** and not the next part. When three changes in a row improved the same part and the judge has not seen the whole result since, propose to show it to them. A user who agrees to each next step has not agreed to the direction.
- **Keep it short when the answers are plain.** For a tool that only the user needs and can describe exactly, one line for each point is enough.

## 1. Read what exists

Read the requirements, the specifications, the decisions, the tests, and the code that they describe. Run the product once. Note what it does that no requirement asks for, and what a requirement asks for that it does not do.

## 2. Write each requirement in one form

| ID | Requirement | Reason | Priority | Covered by |
|---|---|---|---|---|
| REQ-001 | When the server does not answer, the client stops after 10 s and says why | A lost connection is not reported, so a job would hang | Must | F01 |

- **One demand in one row.** If one half can be met without the other, make two rows. A list of the same kind, such as three supported systems, is one demand.
- **Say when it holds:** always, "when ...", "while ...", "if ... goes wrong". These are the patterns of EARS.
- **Pass or fail without an opinion.** Write a number or a behaviour that somebody can observe, not "fast", "few", or "easy".
- **A number without a measurement is provisional.** Mark it, and say where it will be measured and decided. Do not leave it out, and do not present it as measured.
- **Give the reason.** A row without a reason is a wish or a solution. Ask for the problem behind it.
- **Never reuse an ID.** Withdraw a requirement and keep its row. Split an old row when you next change it.
- Existing behaviour that somebody relies on also needs a requirement. Without one, a later change can remove it.

## 3. Look for gaps from four sides

Each side finds gaps that the others miss.

1. **Goals and people.** For each goal and each kind of user, go through the first use, the daily use, the failure, and the update. Where does somebody get stuck?
2. **Quality characteristics** of ISO/IEC 25010:2023: functional suitability, performance efficiency, compatibility, interaction capability, reliability, security, maintainability, flexibility, safety. For each one, name a requirement, or write why there is none.
3. **What goes wrong.** Make a table with a row for each interface (network, API, file, user input, other processes) and these columns: absent, late, stops half-way, twice, too large, wrong content or version, wrong party. For each cell, name a requirement or a condition, or write why it does not matter. Draw the states of a connection or a job where the order of events matters.
4. **Environment.** Which operating systems, versions, devices, and networks are supported, and which are not? Write both.

## 4. Look for contradictions

If the project has a skill for this, such as `spec-consistency`, follow it. If not, compare these pairs, and read the code instead of trusting the documents:

- requirement and acceptance condition: does a condition check every part?
- requirement and code: is each "only", "always", "never", and "by default" true?
- feature and feature: when one leaves work to another, does the other list it?
- condition and test: does the test check what the condition says?
- open questions and later work: is the question already answered?

## 5. Count the nine indicators

Count only requirements that are not withdrawn. Write the count, not only a percentage. Write "not counted" when you did not count it. Never estimate.

| No. | Indicator | How to count | Target |
|---|---|---|---|
| 1 | Reasons | requirements with a reason / all | all |
| 2 | One demand | requirements with one demand / all | all new ones; the number of old ones does not grow |
| 3 | Pass or fail | requirements that can be judged without an opinion / all | all with the highest priority |
| 4 | Conditions | requirements of finished features where acceptance conditions check every part / all of those | all |
| 5 | Tests | conditions of finished features that a passing test names / all of those | all |
| 6 | Provisional numbers | provisional numbers that name where they will be decided / all provisional numbers | all |
| 7 | Quality characteristics | characteristics with a requirement, or a written reason for none / 9 | 9 of 9 |
| 8 | What goes wrong | cells of the table in step 3 with an answer / all cells | all |
| 9 | Open contradictions | contradictions found and not yet settled | 0 |

- An indicator shows where to look. It does not prove that the requirements are right, and none of them looks at the concept. Report next to them how many of the seven points of step 0 are settled, and name the open ones. Do not change a requirement only to improve a number.
- Indicators 1, 5, and the IDs can be checked by a script. Add such a check to the tests of the project when the same miss happens twice.
- Indicators 2, 3, 4, 7, and 8 need judgement. List the IDs that failed, so that somebody else can disagree.

## 6. Decide and record

- Ask the user before you change what a requirement means, choose between goals, or drop something. Propose a value and its reason instead of an open question.
- Sort the gaps: close now, plan as a feature, or leave out on purpose. Write the third kind down with its reason.
- Keep the newest indicators with their date in the requirements document. Give the previous values in the report.
- Report the contradictions, the gaps by priority, the indicators, the provisional numbers, and what you did not check.

## 7. When all work waits

Waiting is a good time for a review, because nothing else is urgent. This step is not for a frozen project. Do this when every open item waits for something outside the project, such as a delivery, an answer, or somebody else's release, and the wait is not about to end. Do it once for each wait, and again only when something has changed since.

1. List what waits, and for what.
2. Look for gaps as in step 3. Also read the open questions of the specifications, the open issues, and what was left out on purpose. Look for goals that the requirements cover only in part.
3. Propose three to five things that can be built and checked during the wait. For each one, give the gap it closes, who gains from it, how it can be tested now, its size, and its drawbacks. Recommend an order, and name what is not worth doing.
4. Let the user choose. Then record the choice as in step 6. Do not build anything before that. "Nothing for now" is a good answer too.
