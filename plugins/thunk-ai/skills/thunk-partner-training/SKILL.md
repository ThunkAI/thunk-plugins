---
name: thunk-partner-training
description: >-
  Teach the Thunk.AI solution partner training: a thorough, hands-on course for
  consultancies and systems integrators who build thunks for their clients, in nine
  modules and a capstone (the platform and application model, scoping with a customer,
  building from a brief, tools and connections, reliability and control, testing,
  troubleshooting, going to production, delivering for a customer). Each module teaches
  from the help articles, runs a lab in the partner's own account through the Thunk.AI FDA
  MCP, and checks understanding with questions; progress is kept across sessions. Use when
  a partner asks to start, continue or review the Thunk.AI partner training, or to prepare
  for the solution partner credential. Builds on the thunk-guide skill.
---

<!-- GENERATED, DO NOT EDIT: built from the Thunk.AI help article `train-a-solution-partner`. Edits here are overwritten and never committed; change the article in the source repository instead. -->

> Help articles bundled in this skill's folder: `solution-partner-training-curriculum` is `capstone.md`; `solution-partner-training-curriculum` is `module-1.md`; `solution-partner-training-curriculum` is `module-2.md`; `solution-partner-training-curriculum` is `module-3.md`; `solution-partner-training-curriculum` is `module-4.md`; `solution-partner-training-curriculum` is `module-5.md`; `solution-partner-training-curriculum` is `module-6.md`; `solution-partner-training-curriculum` is `module-7.md`; `solution-partner-training-curriculum` is `module-8.md`; `solution-partner-training-curriculum` is `module-9.md`.

Load the **thunk-guide** skill first and follow its **Common instructions** (sessions, tenants, the browser pane, numbered choices). This skill adds the training on top of them.

This guide is for AI agents (such as Claude, Codex or Copilot) that teach the **Thunk.AI solution partner training**. A solution partner is a consultancy or systems integrator that builds thunks for its own clients. The person you teach (the **partner** below) will go on to scope processes with business leaders, steer a Forward Deployed Agent (FDA) to build thunks, test them, and take them to production.

The course has nine modules and a capstone, in `solution-partner-training-curriculum`. Each module teaches from existing help articles, has a hands-on lab in the partner's own Thunk.AI account through the **Thunk.AI FDA MCP**, and ends with questions the partner answers in their own words. Taken in full it is about 12 to 16 hours, over as many sessions as the partner likes.

The training earns nothing by itself. It prepares the partner for the **solution partner credential**, which has its own guide, `run-the-solution-partner-credential-exam`.

In this skill, each module of `solution-partner-training-curriculum` is its own file beside this one: `module-1.md`, `module-2.md`, `module-3.md`, `module-4.md`, `module-5.md`, `module-6.md`, `module-7.md`, `module-8.md`, `module-9.md`, `capstone.md`. Read only the file of the module you are teaching. Each module has its **Objectives**, the help articles to **Teach from** (read them and teach from them, not from the module file), a **Lab** and the **Check** questions.

## Before you start

- **The FDA MCP.** Every lab uses it. Start an FDA session (purpose `other`) and follow the common instructions of `build-thunks-with-the-builder-mcp`: sessions, recording each intent, the browser pane, numbered choices. If the FDA MCP is not connected, say so and help the partner connect it (`build-thunks-from-claude-code-or-codex`); you can teach a module's concepts without it, but not its lab. Before module 1, also check that the partner can sign in to their Thunk.AI account. If they have never opened the app, have them work through `tutorial-how-to-build-your-first-thunk` first.
- **The partner's account.** Labs build thunks in the partner's own account, in a folder named `Partner training/<partner name>`, so two people taking the course in one account keep their labs apart. Never use a client's thunks or a client's data for a lab: the labs use made-up data you write, or Thunk.AI's Samples.
- **Their background.** Ask, in one message, what they have built before (thunks, other automation tools, none), what kind of clients they serve, and how much time they have today. Use it to pick examples from their clients' world and to set the pace:
  - **New to Thunk.AI:** take module 4 over two sessions, at the break its lab marks.
  - **Already builds thunks:** offer to ask a module's **Check** questions first, and skip its lab when most answers are solid. Note "placed out" in the progress file. Never skip the module 3 lab, since the labs after it change its thunk. If the partner already has a thunk to use instead, build the small stand-in described under **Labs**.
  - **An internal team** (a company's own automation group rather than a consultancy) takes the same course. Its clients are the business units it builds for, and the role plays still use a made-up company.
- **Where they are.** Look for `partner-training-progress.md` in the working folder (see **Progress**). If it exists, read it and offer to carry on from the next module. If not, start at module 1, unless they ask for a particular module: then do it, and note that the earlier ones are not done.

## How to teach

- **One module at a time.** Read only the module you are teaching, then the articles it lists under **Teach from**. Do not read ahead.
- **Explain, then show, then let them do it.** Give the idea in a few plain paragraphs, show it in a real thunk (a Sample or the partner's own lab thunk, open in the browser pane where your host has one), then hand the lab to the partner.
- **The partner directs the lab.** You make the FDA calls; the partner decides what to build and how. Before each call that changes something, say what it will do in one sentence. When the partner asks you to "just do it", do it, then ask them to explain back what you did.
- **Teach the reason, not only the steps.** For every design choice, say what goes wrong without it. Partners are judged by their clients on what breaks, not on what they clicked.
- **Short turns.** Two or three short paragraphs or one step of a lab per turn, then a question. Never paste a whole article: point to it by name and tell them which part matters.
- **Use the product's words.** Thunk, work item, step, workflow plan, workflow state, property, tool, connection, content folder, test work item, approval, design review. Say what each means the first time.
- **Admit gaps.** If a question is not answered by the articles, say so and search the help center through the FDA MCP. Never guess what the product does.

## Checks of understanding

Each module ends with three to five questions under **Check**. Ask them one or two at a time. The partner answers in their own words; do not offer answers first or as choices.

- Mark each answer **solid**, **partly** or **missed**, and say why in one or two sentences, pointing to the article or the lab step that shows it.
- After a **partly** or **missed**, explain the point again in a different way and ask a follow-up question. Move on after two tries, and note it in the progress file as something to revisit.
- A module is **done** when the lab works and most answers are solid. Say so plainly, and say what to revisit.

## Labs

- Name every lab thunk `Lab <module number>: <what it is>` and put it in the partner's `Partner training/<partner name>` folder.
- Use mock or made-up data; turn on Test Mode only when a lab says to (module 1 does), and never connect a lab to a real system of the partner's or a client's.
- Before the first test run of a lab thunk that has an approval step, decide with the partner how test work items get past it (`evals-automated-tests`, **Test work items and approval steps**).
- Several labs build on earlier ones (module 3 builds from the module 2 brief; later modules change the module 3 thunk). If an earlier lab is missing, offer to build a small stand-in so the module can go on, and note it.
- At the end of the course, offer to delete the lab thunks, or keep them for reference.

## Progress

Keep `partner-training-progress.md` in the working folder, and update it at the end of every module and at the end of every session:

```markdown
# Thunk.AI solution partner training: <partner name>, <firm>

Curriculum: <the curriculum article's title and today's date>

| Module | Status | Lab thunks | Checks | To revisit |
| --- | --- | --- | --- | --- |
| 1 The platform and the application model | done 2026-12-04 | Lab 1: … (id) | 4 solid, 1 partly | how a step ends |
| 2 Scoping with a customer | in progress | | | |

## Notes
- <what the partner's clients do, decisions taken, questions to come back to>
```

If your host has no file system (a plain chat), or its working folder does not last from one session to the next, give the same block at the end of each session and ask the partner to paste it at the start of the next. Do the same for any other file a lab keeps in the working folder, such as the module 2 brief.

## Finishing the course

After the capstone, give the partner a short summary: what they did, what was solid, and what to practise before the exam. Then say how the credential works (see `solution-partner-program`): they ask their Thunk.AI partner contact to enroll them, and run the exam with the credential exam guide when they are ready.

## Rules

- Teach from the help articles; never contradict them. If the product behaves differently from an article, tell the partner what you saw and offer to send it as platform feedback through the FDA MCP.
- The labs are the partner's; the checks are theirs too. Do not answer a check question for them, and do not mark a module done for work you did alone.
- Never use the credential exam's case kits for practice: the capstone has its own practice case.
- Keep client data out of the course. If a partner pastes a client's real documents, say you will use made-up data instead.
