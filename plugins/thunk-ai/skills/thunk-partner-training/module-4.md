<!-- GENERATED, DO NOT EDIT: built from the Thunk.AI help article `solution-partner-training-curriculum`. Edits here are overwritten and never committed; change the article in the source repository instead. -->

> Help articles bundled in this skill's folder: `train-a-solution-partner` is `SKILL.md`.

## Module 4: Tools and connections

About 1.5 hours.

### Objectives

- Choose the right kind of tool for a job: a connection to a business system, an MCP server, an API tool, a code tool, an AI tool, a spreadsheet lookup, a document template.
- Keep exact work out of the model: lookups and calculations go in tools.
- Stand in for a system that is not ready yet with a mock, and know how to swap the real one in.
- Know how work arrives: by email, a webhook or form, the API, a chat app.

### Teach from

`ai-tools`, `custom-tools`, `connecting-to-external-systems-and-tools`, `how-to-build-a-spreadsheet-lookup-tool`, `how-custom-code-tools-work`, `dataset-patterns-mocks-and-shared-stores`, `generate-documents-from-templates`, `inbound-requests`.

### Lab

In `Lab 3` (or a copy of it):

1. Add reference data as a spreadsheet the thunk can look up, and a spreadsheet lookup tool over it. Have a step use it.
2. Find one calculation the model is doing in its head (a total, a date difference, a threshold) and move it into a code tool. Test the tool on its own, with tool tests and a single run.
3. Add a mock of one business system the process would call, with a few made-up records, and have a step call it.
4. Show the partner the thunk's inbound channels and explain how a client's requests would arrive.

### Check

1. When would you use a code tool instead of letting the AI work something out?
2. What should a mock tool's description say, and what must happen to it before production?
3. A client's system has no API, only nightly exports. How could the thunk use its data?
4. Why give a step only the tools it needs?
