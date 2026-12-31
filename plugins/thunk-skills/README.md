# Thunk.AI Skills

Build, test and analyze [Thunk.AI](https://thunk.ai) thunks from Claude: AI agents that carry
out a business process step by step, with your tools and human review where you need it.

This plugin carries:

- **The `thunk-guide` skill**: which Thunk.AI help articles to read, the order to build a
  thunk in, and how to test, troubleshoot and clean up a thunk.
- **The `thunk-deployment-readiness` skill**: checks whether a thunk is ready to go into
  production, and fixes what you agree to.
- **The `ai-automation-advisor` skill**: helps a business leader find where AI agents fit in
  their organization, and writes a project brief to build from.
- **The `thunk-partner-training` skill**: teaches the Thunk.AI solution partner training, with
  hands-on labs in your own account.
- **The `thunk-partner-credential` skill**: runs the solution partner credential exam, which
  Thunk.AI then grades.
- **Thunk commands** (Claude Code): `/thunk <name or id>` chooses a thunk and opens it, with
  Analyze, Explain, Debug errors and Suggest improvements above the prompt until you close them;
  `/thunk-analyze`, `/thunk-explain`, `/thunk-debug`, `/thunk-improve`, `/thunk-test`,
  `/thunk-build` and `/thunk-tour` ask for the common things; `/thunk-help` opens a pane that
  lists them. The bar shows in the Claude desktop app's Code tab. They do not run in claude.ai or
  Cowork.
- **Next steps** (Codex): hooks that tell Codex the suggested next step after it uses a Builder
  tool, and welcome you with things to try on your first session. Codex asks you to trust the
  hooks once, and again after an update that changes them.

The FDA MCP tools come from the plugin for your Thunk.AI tenant, which installs this one
with it.

## Install

Add the Thunk.AI marketplace (the public one is below; a private edition comes with its own),
then install your tenant's plugin from it with `/plugin`:

```bash
claude plugin marketplace add ThunkAI/thunk-plugins
```

Then run `/mcp`, select
its `thunk-fda` server, choose **Authenticate** and sign in with your Thunk.AI account.
Run `/thunk-help` to see what you can do.

## Files

| Path | What it is |
| --- | --- |
| `skills/` | The skills, built from help-center articles (not committed in thunk-web) |
| `hooks/register.tsx` | The Claude Code hooks module: the thunk commands, bar, pane and guide gate |
| `hooks/pane.test.tsx` | Its tests: `claude plugin test .` |
| `types/index.d.ts` | The module's `$.state` contract |
| `.codex-plugin/plugin.json` | Codex's manifest; `.claude-plugin/plugin.json` is Claude's |
| `codex-hooks.json`, `hooks/codex/` | The Codex hooks: the next-steps rule, the follow-ups and the first-run welcome |

## License

Apache-2.0
