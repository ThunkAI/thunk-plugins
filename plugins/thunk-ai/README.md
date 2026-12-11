# Thunk.AI

Build, test and analyze [Thunk.AI](https://thunk.ai) thunks from Claude. A thunk is an AI
workflow automation: an agent that carries out a business process step by step, with your tools,
connections to your business systems and human review where you need it.

## What this plugin contains

- **The Thunk.AI FDA tools** — an MCP server at `https://postern.thunk.ai/api/builder/mcp`. Its
  tools create, edit, run, test and inspect thunks as your own Thunk.AI account. You sign in to
  Thunk.AI the first time Claude uses it.
- **The `thunk-guide` skill** — which [Thunk.AI help articles](https://info.thunk.ai) to read for
  a task, the order to build a thunk in, and how to test, troubleshoot and clean up a thunk.
- **More skills** — `thunk-deployment-readiness` (check a thunk is ready for production and fix
  what blocks it), `ai-automation-advisor` (advise a business leader on agentic AI automation),
  and `thunk-partner-training` / `thunk-partner-credential` (the Thunk.AI solution partner course
  and exam).
- **A Thunk.AI pane** (Claude Code and the desktop app's Code tab only) — a pane beside the chat
  with a first-run welcome and things to try, and a suggested next step after Claude uses a
  Thunk.AI tool. `/thunk` opens it.
- **A guide check** (Claude Code and the desktop app's Code tab only) — a Thunk.AI tool call made
  before Claude has loaded the `thunk-guide` skill is refused, with a note telling Claude to load
  the skill first. Once it is loaded, calls run as usual.

## Install

Add **Thunk.AI** from Claude's plugin directory, or in Claude Code:

```bash
/plugin install thunk-ai --marketplace ThunkAI/thunk-claude-marketplace
```

Claude Code 2.1.275 or later. The plugin is the same either way. Install either this plugin or
the `thunk-prod` plugin from the `ThunkAI/thunk-plugins` marketplace, not both: with both, the
skills load twice.

## Data

- The tools send what Claude passes them to Thunk.AI, and return your Thunk.AI data to Claude.
  Thunk.AI's [privacy policy](https://thunk.ai/legal/privacy-policy) applies.
- The pane keeps, in this plugin's own store, up to 8 of your thunks from the last full thunk list
  Claude fetched (id, name, link, phase and folder) and two settings: whether you have seen the
  welcome, and whether you hid its button. The pane itself calls no server.

## Help

[info.thunk.ai](https://info.thunk.ai) has the guides.
