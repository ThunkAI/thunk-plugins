<!-- GENERATED, DO NOT EDIT: built from the Thunk.AI help article `solution-partner-training-curriculum`. Edits here are overwritten and never committed; change the article in the source repository instead. -->

> Help articles bundled in this skill's folder: `train-a-solution-partner` is `SKILL.md`.

## Module 6: Testing

About 1.5 hours.

### Objectives

- Write a test plan for a thunk: which cases, which expected results, and what "good enough to go live" means.
- Turn past cases into test work items with expected results, and run them after every change.
- Test custom tools on their own, and test a conversation with a simulated user.

### Teach from

`shipping-enterprise-thunks-testing-and-quality-principles`, `building-a-test-plan`, `evals-automated-tests`, `testing-custom-tools`, `test-a-conversation-with-a-simulated-user`, `manual-testing`.

### Lab

1. With the partner, write a short test plan for `Lab 3`: the rules the process follows, a case for each rule and for each boundary (just under and just over a limit), and the pass bar.
2. Create at least eight test work items with expected results. Give each a neutral name, the customer or case it is about, never the expected result (`evals-automated-tests`). Before the first run, decide with the partner how test work items get past the module 5 approval (`evals-automated-tests`, **Test work items and approval steps**). Run them as a test run, and read the failures together.
3. Make one change to a step's directions, re-run the tests, and compare.
4. Add tool tests to the code tool from module 4 for a failure or not-found case (its normal cases were tested in module 4).

### Check

1. Why test the boundaries of a rule, not only typical cases?
2. A test passes on one run and fails on the next. What do you do?
3. What should decide whether the thunk is good enough to go live, and who decides it?
4. Why keep tests for custom tools separate from tests of the whole thunk?
