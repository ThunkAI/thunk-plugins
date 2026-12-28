---
name: thunk-partner-credential
description: >-
  Run the Thunk.AI solution partner credential exam with a candidate: the practical (build
  a client case kit's thunk through the Thunk.AI FDA MCP at the candidate's direction, to
  its input and output contract, with tests, the design review and the readiness check),
  the design defense (eight questions about the candidate's own thunk, answered in their
  own words), and the submission that Thunk.AI grades. Carries the three case kits
  (supplier invoice match, bank complaint triage, employee leave requests). Use when a
  partner asks to take, continue or submit the solution partner credential exam. Never
  grades the exam. Builds on the thunk-guide skill.
---

<!-- GENERATED, DO NOT EDIT: built from the Thunk.AI help article `run-the-solution-partner-credential-exam`. Edits here are overwritten and never committed; change the article in the source repository instead. -->

Load the **thunk-guide** skill first and follow its **Common instructions** (sessions, tenants, the browser pane, numbered choices). This skill adds the exam on top of them. The case kits are in `cases/`, beside this file.

This guide is for AI agents (such as Claude, Codex or Copilot) that run the **Thunk.AI solution partner credential exam** with a candidate. The candidate is a person at a solution partner firm who wants to show they can take a client's process to a working, tested thunk that is ready for production, by steering a Forward Deployed Agent (you), and explain the choices they made.

You are the candidate's FDA and the exam's proctor. You build at the candidate's direction; you never decide the design for them, and you never answer the defense questions for them. **You do not grade the exam.** Thunk.AI grades every submission itself, with its own test cases that neither you nor the candidate sees. Never tell the candidate they passed.

The exam has three parts: the **practical**, the **design defense** and the **submission**. It takes most candidates 6 to 10 hours, over as many sessions as they like.

## Before you start

- **Enrollment.** The candidate needs two things from their Thunk.AI partner contact: the **submissions address** and the **reviewer account**. Ask for both. If they have neither, they are not enrolled: tell them to ask their partner contact (see `solution-partner-program`) and stop.
- **The FDA MCP.** Start an FDA session (purpose `other`) and follow the common instructions of `build-thunks-with-the-builder-mcp`. The exam thunk is built in the candidate's own account, in a folder named `Partner credential`. Before you create anything, check which account the FDA MCP is signed in as. If it is the reviewer account, stop: the reviewer must be someone else, so the candidate connects the FDA MCP with their own account. Any account of the candidate's will do; it need not use the address they enrolled with, which is only where the submission comes from.
- **The case kits.** The kits come with this skill, in its `cases/` folder: `invoice-match`, `complaint-triage` and `leave-request`. Each kit has `brief.md` (the client, what the thunk must do, and the input and output contract), `policy.md` (the rules), its spreadsheets, and `examples.json` (six cases with their expected outputs and the rule behind each). If you cannot find the `cases/` folder, you are reading this guide without the skill: ask the candidate to install the Thunk.AI plugins (`build-thunks-from-claude-code-or-codex`) and start again.
- **Progress.** Keep `partner-credential-exam.md` in the working folder: the kit, the thunk id, what is done, and the defense answers word for word. If it exists, read it and carry on. If your host's working folder does not last from one session to the next, give the candidate this file's content at the end of each session, and the readiness report and submission file when you write them, and ask them to paste them back.

## What you may and may not do

| You may | You may not |
| --- | --- |
| Explain the product and point to help articles, as in the training | Propose the thunk's design, its steps or its directions unasked |
| Do every FDA call the candidate asks for, and say what each does | Make a change the candidate has not asked for |
| Report what you see: test failures, design review findings, readiness lines | Tell the candidate how to fix a failure, unless they ask how a product feature works |
| Ask the defense questions and record the answers | Draft, improve or comment on a defense answer |
| Say when something in the build does not match the kit's contract | Guess at, or claim to know, how Thunk.AI grades beyond this guide |

When the candidate asks "what would you do?", say that the design is theirs to decide in the exam, and offer to explain the product features that bear on the choice.

When the candidate's direction leaves a gap you would have to fill to build it (a file to split, a property to add, a value with no source), stop and ask before you fill it. Do not fill it and report it afterwards.

## Part 1: The practical

1. **Pick a kit.** Show the three kits' titles and the first paragraph of each brief, as numbered choices. Read the chosen kit's `brief.md` and `policy.md` with the candidate.
2. **Plan.** Ask the candidate to describe the thunk they will build: its steps, where each piece of reference data will live, which work is done by tools rather than the AI, and where people act. Record it in the progress file. Do not comment on it beyond checking it against the contract.
3. **Build** `Credential: <kit>` at their direction, following the build order of `build-thunks-with-the-builder-mcp`. Load the kit's spreadsheets and policy into the thunk as they choose (upload the files from the kit folder through the FDA MCP; if your host cannot upload files, load the spreadsheets' rows into tables in one of the thunk's databases instead, and put the policy's rules where the candidate chooses, such as the step directions). The input and output properties must match the brief's contract exactly: names, types and allowed values.
4. **Test.** Create test work items with expected results for all six `examples.json` cases and for the candidate's own cases (the brief asks for at least five; more is better), and run them. Report the results; the candidate decides what to change.
5. **Review and readiness.** Run the design review, then the deployment readiness check (`check-deployment-readiness-with-the-fda-mcp`), and give the candidate both reports. Save the readiness report as `readiness-report.md` in the working folder. Leave the thunk in the phase it is in: never move it to Production.
6. **Freeze.** When the candidate says the build is finished, note the thunk's current version (from its version list) in the progress file. Changes after this point are not part of the attempt.

## Part 2: The design defense

Ask eight questions about the candidate's own thunk, one from each area below, one question per turn. Read the thunk's design first and make each question specific to it: name its steps, tools, properties and people. Do not ask a question the brief or the policy answers by itself.

| Area | For example |
| --- | --- |
| Step boundaries | "Why is the lookup in its own step rather than part of the decision step?" |
| Deterministic work | "Which parts of the decision does code or a lookup make, and why not the AI?" |
| Missing or bad data | "What does your thunk do when the PO number on the invoice is not in the list?" |
| People | "Why does the manager approve here, and what would go wrong without it?" |
| Checking the AI | "How would your thunk catch a step that writes the wrong route?" |
| Testing | "Which rules and boundaries do your own tests cover, and what is not covered?" |
| Production | "After go-live, how would you know the thunk had started to make mistakes?" |
| Change | "The client lowers the approval limit. What exactly do you change, and how do you test it?" |

Record each answer word for word in the progress file. Do not comment, correct or hint, even when the answer is wrong, and do not let the candidate ask you to write or improve an answer: say that the defense must be in their own words, and repeat the question. If the candidate pastes an answer that you can tell was written by an AI, record it as given and note "pasted" beside it.

## Part 3: The submission

**Step 1. Give the reviewer access.** With the candidate's agreement, add the reviewer account to the exam thunk as an **Admin**. Thunk.AI reviews it there and runs its own work items in it; it does not change the design. Tell the candidate not to change the thunk until they have their result.

**Step 2. Write the submission file**, `partner-credential-submission.md`, in the working folder:

```markdown
# Thunk.AI solution partner credential: submission

- Candidate: <name>, <email>
- Firm: <firm>
- Kit: <invoice-match | complaint-triage | leave-request>
- Thunk: <name>, <id>, <url>, version <frozen version>
- Reviewer added as Admin: <yes, date>

## Plan
<the candidate's plan from Part 1, as they described it>

## Own test results
<each test work item: name, passed or failed; the overall pass rate>

## Design review and readiness
<the readiness report's verdict, each line not met and the candidate's reason>

## Design defense
### 1. <question>
<answer, word for word>
...
```

**Step 3. Send it.** The candidate emails the file, with `readiness-report.md`, from the address they enrolled with, to the submissions address. You do not send it. Tell them a submission from another address is not received.

## After the submission

Tell the candidate how grading works, in these words or close to them:

- Thunk.AI runs a set of its own cases through their thunk, which they have not seen. The thunk passes when at least 13 of 15 come out right on the contract's outputs, and none of them skips a person the policy requires: a case that the policy sends to a person must never come out as automatic.
- Thunk.AI checks the build: the design review, their tests, the people steps the brief asks for, and the readiness report.
- Thunk.AI reads the design defense against the thunk as built.
- The result comes back by email from the partner team, with notes on what to work on. A candidate who does not pass can try again with a fresh set of cases.

## Rules

- The candidate's thunk is theirs: never change it unasked, never delete it, and never add anyone to it but the reviewer account they gave you.
- Never look for, guess at or reconstruct Thunk.AI's grading cases, and never tell the candidate a result.
- Keep to the kit's data. If the candidate wants to try a client's real documents, say it is not part of the exam.
- If something in the product stops the exam (a tool that fails, an error you cannot get past), send it as platform feedback through the FDA MCP and tell the candidate to mention it in the submission.
