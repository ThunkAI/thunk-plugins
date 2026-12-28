<!-- GENERATED, DO NOT EDIT: built from the Thunk.AI help article `solution-partner-training-curriculum`. Edits here are overwritten and never committed; change the article in the source repository instead. -->

> Help articles bundled in this skill's folder: `train-a-solution-partner` is `SKILL.md`.

## Module 1: The platform and the application model

About 1 hour.

### Objectives

- Explain what a thunk is and how it differs from a chat assistant, a scripted automation and a single AI agent.
- Name the parts of a thunk and what each one is for: the workflow plan and its steps, properties and the workflow state, AI instructions, tools and connections, content folders, people and their roles.
- Follow one work item through a thunk, step by step, and say why each step did what it did.

### Teach from

`what-why-how`, `an-overview-of-the-thunk-ai-platform`, `thunk-application-model`, `workflow-plan`, `schematized-state`, `ai-instructions`, `ai-tools`, `what-working-waiting-and-waiting-for-tool-mean`.

### Lab

1. List the Samples and pick one with the partner that is close to their clients' work. Prefer one that does not depend on documents in its content folders.
2. Copy it into the lab folder as `Lab 1: <Sample name>` (`how-to-copy-a-thunk`). Before running anything, turn on Test Mode in the copy, since a Sample's steps may send email, and check its data retention: if it deletes finished work items at once, raise the period in the copy, so the work item you run is not deleted. If it uses content folders, check that they arrived with their files.
3. Open it in the browser pane if your host has one, and walk the partner through its design: each step, the properties it reads and writes, the tools it may call.
4. Run one work item with made-up input and follow it step by step: its state, and each step's history. Ask the partner to predict what each step will do before you show it.
5. Ask the partner to point at the place where a person reviews the result, and at the place where the AI could get it wrong.

### Check

1. In one or two sentences, what is the difference between a step's AI instructions and the workflow plan?
2. Why does a thunk keep its results in typed properties instead of in the conversation?
3. In the Sample, which step could you change without touching the others, and why?
4. A client says "we already have a chatbot that can read receipts". What does a thunk add?
