<!-- GENERATED, DO NOT EDIT: built from the Thunk.AI help article `solution-partner-training-curriculum`. Edits here are overwritten and never committed; change the article in the source repository instead. -->

> Help articles bundled in this skill's folder: `train-a-solution-partner` is `SKILL.md`.

## Module 7: Troubleshooting and analysis

About 1.5 hours.

### Objectives

- Start from a specific run, find which step went wrong and why, and fix the cause rather than the symptom.
- Run a health check on a thunk, and improve a thunk without breaking what works.
- Use the work log, the issues list and the design review.

### Teach from

`analyze-a-thunk-with-the-builder-mcp` (Scenarios A and B), `reading-a-failed-run`, `step-diagnostics`, `troubleshooting-ai-reliability-issues`, `thunk-work-log`, `check-a-thunks-health-where-to-start`, `workflow-review`.

### Lab

1. If the partner's `Lab 3` already has failing tests that nobody has explained, use those, and skip to step 2. Otherwise copy `Lab 3` to `Lab 7: fault` (`how-to-copy-a-thunk`) and, without telling the partner what, make one realistic change that breaks some work items: a direction that contradicts the policy, a tool removed from a step, a choice value renamed. Record what you changed in the progress file's notes, not in the chat. If the progress block goes through the chat (see **Progress** in `train-a-solution-partner`), leave the fault out of it until the partner has found it.
2. Run the tests. The partner finds the fault from the runs, following Scenario A of `analyze-a-thunk-with-the-builder-mcp`: which work item, which step, what the step saw, what it did. Ask questions that lead them to look in the right place; do not name the fault.
3. The partner fixes it, re-runs the tests and explains what went wrong.
4. Run the design review on `Lab 3` and go through its findings together.

### Check

1. Why start from one failed run instead of rewriting the directions?
2. What is the difference between a step that errored and a step that did the wrong thing?
3. What did the design review find that your tests did not?
4. How would you make a fix to a thunk that is already in production?
