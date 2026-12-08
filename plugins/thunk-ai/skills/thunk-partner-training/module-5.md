<!-- GENERATED, DO NOT EDIT: built from the Thunk.AI help article `solution-partner-training-curriculum`. Edits here are overwritten and never committed; change the article in the source repository instead. -->

> Help articles bundled in this skill's folder: `train-a-solution-partner` is `SKILL.md`.

## Module 5: Reliability and control

About 1.5 hours.

### Objectives

- Explain why reliability, not capability, is what keeps agent projects out of production, and how the platform controls the AI.
- Put people where the risk is: approvals and review steps.
- Use conditions, finish checks and tool availability to keep each step on its rails.

### Teach from

`ai-reliability-concepts-and-principles`, `ai-reliability-mechanisms`, `ai-agent-execution-within-an-ai-guardian`, `set-human-approval-gates-for-your-workflow`, `run-a-step-only-when-a-condition-matches`, `conditional-tool-availability`, `how-an-ai-agent-ends-a-run`, `choose-how-a-step-handles-errors-and-when-it-saves-results`.

### Lab

In `Lab 3`:

1. Add an approval where the brief says a person decides, and run a work item that reaches it. Show the partner where the approver acts (`find-work-that-is-waiting-on-you`).
2. Add a condition so a step runs only for some work items, and a finish check on a step's output. Run one work item that should trip the check, and look at what happened.
3. Ask the partner to name the riskiest thing an AI step in their thunk could do wrong, and what now stops it.

### Check

1. What does the platform control that the AI does not?
2. Where would you put an approval in your thunk, and what would make you remove it later?
3. What is the difference between a step's condition and its finish check?
4. A step sometimes skips a lookup and guesses. Name two ways to stop that.
