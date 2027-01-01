import { atom, read, update } from "claude-code";
import type { EngineInterface, Register } from "claude-code";

import type { Account, CurrentThunk, Request, Thunk } from "../types";

const PANE = "thunk-home";
const TITLE = "Thunk.AI";

// Thunk.AI's amber accent (the webapp theme's info and folder accent). Only the mark and the
// welcome card's border use it: as text on a light background it is too faint to read, so
// words keep the person's theme colors.
const AMBER = "#eaa606";

// A Builder (FDA MCP) tool's name: mcp__plugin_<tenant plugin>_thunk-fda__<tool> for a tenant
// plugin's server, mcp__<server>__<tool> for one added by hand. No tenant is named here: the
// public and private exports refuse a file that names another edition's tenant.
const BUILDER_TOOL = /^mcp__(.+)__([a-z_]+)$/;

const account = atom(
  { plugin: "thunk-skills", key: "account" } as const,
  {
    kind: "unknown",
  } as Account,
);
// The name in a get_thunk result, when there is one.
function thunkName(text: string | undefined) {
  try {
    return cleanName((JSON.parse(text ?? "") as { name?: unknown }).name);
  } catch {
    return undefined;
  }
}

// Whether this session loaded the thunk-guide skill. Until it has, Builder tool calls that read or
// change a thunk are refused (see the guide gate in register). An atom, not a module variable, so a reload of this
// module mid-session does not refuse calls again.
const guideRead = atom(
  { plugin: "thunk-skills", key: "guideRead" } as const,
  false,
);

// The skill the gate waits for: bare, or under any plugin's prefix. This plugin's is
// thunk-skills:, but the single-plugin upload edition bundles the skill into the tenant plugin
// (<tenant plugin>:thunk-guide), and the export does not rewrite this pattern.
const GUIDE_SKILL = /^([\w-]+:)?thunk-guide$/;

// A Builder server: a tenant plugin's thunk-fda, or one added by hand under a name like it, such
// as a claude.ai connector (claude_ai_Thunk_AI_FDA). thunk-builder, the server's name until 2026-11-04, still counts: an install made before the
// rename keeps that name until the plugin updates.
// Narrower than "contains thunk", so other Thunk.AI servers (the ops server, mcp__thunk__*) are
// never refused.
const GUIDE_GATED_SERVER = /thunk.*(builder|fda)/i;

// Builder tools that read or change no thunk, so they run without the guide. Skills that build
// nothing, such as the advisor, need only these.
const GUIDE_FREE_TOOLS = new Set([
  "create_session",
  "get_help_article",
  "search_help_center",
  "show_visual",
]);

// The thunk the person chose with a command. Only a command sets it: the band above the prompt
// offers actions on it, and the thunk commands use it when they are given no thunk.
const current = atom(
  { plugin: "thunk-skills", key: "current" } as const,
  null as CurrentThunk | null,
);

const STARTERS: Request[] = [
  {
    label: "Build my first thunk",
    prompt:
      "I am new to Thunk.AI. Interview me briefly about a business process I want to automate, then build it as a thunk and open it in the browser pane so I can watch.",
  },
  {
    label: "Take a guided tour",
    prompt:
      "Give me a guided tour of Thunk.AI in the browser pane, using one of the public sample thunks: what a thunk is, its workflow plan, steps, tools and a work item run.",
  },
  {
    label: "What can Thunk.AI do for me?",
    prompt:
      "Ask me what my role and team are, then suggest three processes Thunk.AI could automate for me, with one sentence each on how.",
  },
];

// Thunk names and ids come from server data and command arguments, and go into prompts submitted
// as the person's own words, so neither may carry quotes, line breaks or other control characters.
const THUNK_ID = /^[A-Za-z0-9_=+-]{1,64}$/;

function cleanId(id: unknown) {
  return typeof id === "string" && THUNK_ID.test(id) ? id : undefined;
}

function cleanName(name: unknown) {
  const text =
    typeof name === "string"
      ? name
          .replace(/[\u0000-\u001f\u007f"“”`]/g, " ")
          .replace(/\s+/g, " ")
          .trim()
      : "";
  return text ? text.slice(0, 80) : undefined;
}

// How a prompt names a thunk. A thunk the person named that Claude has not listed has no id yet:
// what they typed may be its name or its id.
function thunkRef(thunk: CurrentThunk) {
  if (!thunk.id) {
    return `"${thunk.name}" (a name or an id)`;
  }
  return thunk.name
    ? `"${thunk.name}" (id ${thunk.id})`
    : `with id ${thunk.id}`;
}

// What the person can ask about a thunk: a command for each, and a button on the band for those
// with a label.
const THUNK_ACTIONS: {
  command: string;
  description: string;
  label?: string;
  prompt: (thunk: CurrentThunk) => string;
}[] = [
  {
    command: "thunk-analyze",
    description: "What a thunk does and how its recent work items went",
    label: "Analyze",
    prompt: (thunk) =>
      `Analyze my thunk ${thunkRef(thunk)}: what it does, how its recent work items went (passed, failed, time taken) and anything that looks wrong.`,
  },
  {
    command: "thunk-explain",
    description: "Explain a thunk in plain terms",
    label: "Explain",
    prompt: (thunk) =>
      `Explain my thunk ${thunkRef(thunk)} in plain terms: its goal, its workflow plan and steps, the tools and connections it uses, and where people review its work.`,
  },
  {
    command: "thunk-debug",
    description: "Find a thunk's errors and their causes, changing nothing",
    label: "Debug errors",
    prompt: (thunk) =>
      `Find the errors and failed work items on my thunk ${thunkRef(thunk)}, explain the cause of each, and propose the smallest fix. Don't change anything yet.`,
  },
  {
    command: "thunk-improve",
    description: "Suggest improvements to a thunk, changing nothing",
    label: "Suggest improvements",
    prompt: (thunk) =>
      `Suggest the three most useful improvements to my thunk ${thunkRef(thunk)} (reliability, speed, cost, or the clarity of its instructions), most valuable first. Don't change anything yet.`,
  },
  {
    command: "thunk-test",
    description: "Run a realistic test work item on a thunk",
    prompt: (thunk) =>
      `Create a realistic test work item on my thunk ${thunkRef(thunk)}, run it and walk me through what each step did.`,
  },
];

// The thunk the person named: the one in the last list Claude ran with that id or name, else what
// they typed. Undefined when they typed nothing usable.
async function namedThunk(
  $: EngineInterface,
  args: string,
): Promise<CurrentThunk | undefined> {
  const typed = cleanName(args);
  if (!typed) {
    return undefined;
  }
  const state = await read($, account);
  const listed = state.kind === "ready" ? state.thunks : [];
  const known =
    listed.find((one) => one.id === typed) ??
    listed.find((one) => one.name.toLowerCase() === typed.toLowerCase());
  return known ? { id: known.id, name: known.name } : { name: typed };
}

// Fills in the chosen thunk's id and name once Claude reads it, when the person typed only one of
// them. It never changes which thunk is chosen.
async function completeCurrent(
  $: EngineInterface,
  id: string,
  name: string | undefined,
) {
  const chosen = await read($, current);
  const isChosen =
    chosen &&
    (chosen.id
      ? chosen.id === id
      : chosen.name === id ||
        chosen.name?.toLowerCase() === name?.toLowerCase());
  if (isChosen) {
    await update($, current, () => ({ id, ...(name ? { name } : {}) }));
  }
}

// The guide gate: why a Builder tool call before the thunk-guide skill loaded is refused, or
// undefined to let the call run.
async function guideRefusal($: EngineInterface, tool: string) {
  const [, server, name] = BUILDER_TOOL.exec(tool) ?? [];
  if (
    !server ||
    !GUIDE_GATED_SERVER.test(server) ||
    GUIDE_FREE_TOOLS.has(name) ||
    (await read($, guideRead))
  ) {
    return undefined;
  }

  return (
    // No plugin prefix: the upload edition bundles the skill under the tenant plugin's name.
    "Load the thunk-guide skill (Skill tool) before using the Thunk.AI " +
    "FDA MCP tools, then retry this call."
  );
}

type Shown = {
  thunkId?: unknown;
  name?: unknown;
  url?: unknown;
  productionMode?: unknown;
  folderPath?: unknown;
};

// The plugin never calls the Builder server itself: a plugin's own MCP call goes through the
// person's permissions with no one to approve it (auto mode refuses it outright), and a plugin
// cannot approve its own call in the desktop app. It keeps the thunks from the last unfiltered
// list_thunks Claude ran instead, in $.store so the next session starts with them. The pane does
// not list them (too noisy); they match a thunk named in a command, count in the status line and
// name the pane's example requests.
const SHOWN = 8;

// The thunks in a list_thunks result, or undefined when the call was filtered (a search, a
// folder, a tag, a later page, a page smaller than the pane shows, shared or samples only), so
// the pane never shows a partial list as "your thunks".
function listedThunks(
  input: Record<string, unknown>,
  text: string | undefined,
) {
  const isFiltered =
    // `folder` and `after` too: a server older than this plugin still takes the old folder
    // filter and paging names.
    ["search", "folderPath", "folder", "tag", "pageToken", "after"].some(
      (key) => input[key] !== undefined,
    ) ||
    (typeof input.limit === "number" && input.limit < SHOWN) ||
    (input.access !== undefined &&
      input.access !== "owned" &&
      input.access !== "all");
  if (isFiltered || !text) {
    return undefined;
  }
  try {
    const listed = JSON.parse(text) as { items?: unknown };
    const items = (Array.isArray(listed.items) ? listed.items : []) as Shown[];
    return items
      .filter((item) => cleanId(item.thunkId))
      .slice(0, SHOWN)
      .map((item): Thunk => ({
        id: cleanId(item.thunkId) ?? "",
        name: cleanName(item.name) ?? "Untitled thunk",
        url: String(item.url),
        phase: String(item.productionMode ?? ""),
        folder: String(item.folderPath ?? "/"),
      }));
  } catch {
    return undefined;
  }
}

// The band and the status line are for the Claude apps: in the terminal they crowd the prompt and
// take Tab stops. The desktop app attaches its surface after session.start, so the status line is
// written on the first app surface. Module state: a reload runs session.start again.
let isInApp = false;

async function enterApp($: EngineInterface) {
  if (isInApp) {
    return;
  }
  isInApp = true;
  const state = await read($, account);
  if (state.kind === "ready") {
    await showThunks($, state.thunks, state.listedAt);
  }
}

async function showThunks(
  $: EngineInterface,
  thunks: Thunk[],
  listedAt: number,
) {
  await update(
    $,
    account,
    () => ({ kind: "ready", thunks, listedAt }) as Account,
  );
  if (isInApp) {
    $.ui.status(
      `Thunk.AI · ${thunks.length === SHOWN ? `${SHOWN}+` : thunks.length} thunks`,
    );
  }
}

// The commands the pane lists. Claude loads the thunk-guide skill on its own when a request
// needs it, so the skill is not listed.
const COMMANDS: [string, string][] = [
  ["/thunk <name or id>", "choose a thunk and open it"],
  ["/thunk-analyze [thunk]", "how it is doing"],
  ["/thunk-explain [thunk]", "what it does"],
  ["/thunk-debug [thunk]", "why work items fail"],
  ["/thunk-improve [thunk]", "what to make better"],
  ["/thunk-test [thunk]", "run a test work item"],
  ["/thunk-build [process]", "build a new thunk"],
  ["/thunk-tour", "a guided tour"],
  ["/thunk-help", "open this pane"],
  ["/mcp", "sign in to the Thunk.AI FDA server"],
];

// Submits a request the person asked for with a button or a command, as their own words, without
// the frame Claude Code puts around a plugin's message.
function ask($: EngineInterface, text: string) {
  void $.prompt.submit({ text, asUser: true });
}

// A command's request. The engine refuses a submit made from a command.run hook, which would wait
// on the turn the command holds, `consent` or not; one made from a timer goes in once the command
// is done (checked in Claude Code 2.1.358).
function askAfterCommand($: EngineInterface, text: string) {
  $.clock.after(0, () => ask($, text));
}

export const register: Register = (on) => {
  on("session.start", async ($, e, nextHook) => {
    await $.command.register({
      name: "thunk",
      description: "Choose a thunk and open it in the browser pane",
      argumentHint: "<thunk name or id>",
    });
    for (const action of THUNK_ACTIONS) {
      await $.command.register({
        name: action.command,
        description: action.description,
        argumentHint: "[thunk name or id]",
      });
    }
    await $.command.register({
      name: "thunk-build",
      description: "Build a new thunk with Claude",
      argumentHint: "[process to automate]",
    });
    await $.command.register({
      name: "thunk-tour",
      description: "Take a guided tour of Thunk.AI",
    });
    await $.command.register({
      name: "thunk-help",
      description: "Open the Thunk.AI pane: what you can do and the commands",
    });

    isInApp = false;
    const cached = (await $.store.get("thunks")) as
      { thunks: Thunk[]; listedAt: number } | undefined;
    if (cached && Array.isArray(cached.thunks)) {
      await showThunks($, cached.thunks, cached.listedAt);
    }
    const surfaces = await $.session.surfaces().catch(() => []);
    if (e.isInteractive && surfaces.some((one) => one !== "terminal")) {
      await enterApp($);
    }

    return nextHook(e);
  });

  on("session.attach", async ($, e, nextHook) => {
    const attached = await nextHook(e);
    if (e.surface !== "terminal") {
      await enterApp($).catch(() => undefined);
    }

    return attached;
  });

  on("command.run", { command: "thunk" }, async ($, e) => {
    const thunk = await namedThunk($, e.args);
    if (!thunk) {
      return { text: "Name a thunk: /thunk <name or id>." };
    }
    await update($, current, () => thunk);
    askAfterCommand($, `Open my thunk ${thunkRef(thunk)} in the browser pane.`);

    return { text: `Chose thunk ${thunk.name}.` };
  });

  for (const action of THUNK_ACTIONS) {
    on("command.run", { command: action.command }, async ($, e) => {
      const named = await namedThunk($, e.args);
      if (named) {
        await update($, current, () => named);
      }
      const thunk = named ?? (await read($, current));
      if (!thunk) {
        return {
          text: `Name a thunk: /${action.command} <name or id>, or choose one with /thunk.`,
        };
      }
      askAfterCommand($, action.prompt(thunk));

      return { text: `Asking about thunk ${thunk.name ?? thunk.id}.` };
    });
  }

  on("command.run", { command: "thunk-build" }, async ($, e) => {
    // The person's own words about their process, kept whole but on one line.
    const process = e.args.replace(/\s+/g, " ").trim();
    askAfterCommand(
      $,
      process
        ? `Interview me briefly about this business process, then build it as a thunk and open it in the browser pane so I can watch: ${process}`
        : STARTERS[0]!.prompt,
    );

    return { text: "Starting a new thunk." };
  });

  on("command.run", { command: "thunk-tour" }, async ($) => {
    askAfterCommand($, STARTERS[1]!.prompt);

    return { text: "Starting the tour." };
  });

  on("command.run", { command: "thunk-help" }, async ($) => {
    await $.ui.open({ id: PANE, title: TITLE, focus: true });

    return { text: "Thunk.AI pane opened." };
  });

  // The guide gate: a Builder tool call before the thunk-guide skill loaded is refused, and the
  // refusal tells Claude to load it with the Skill tool, which opens the gate.
  on("tool.call", async ($, e, nextHook) => {
    // A gate that fails lets the call run.
    const refusal = await guideRefusal($, e.tool).catch(() => undefined);
    if (refusal) {
      return { deny: refusal };
    }

    const ran = await nextHook(e);
    const isOk =
      !("deny" in ran && ran.deny) && !("isError" in ran && ran.isError);

    // Not a skill.prompt hook: a managed Claude Code's policy skips that event for plugins the
    // organization does not own, and shows the person a notice each time.
    if (
      isOk &&
      e.tool === "Skill" &&
      GUIDE_SKILL.test(
        String((e as unknown as Record<string, unknown>).skill ?? ""),
      )
    ) {
      await update($, guideRead, () => true).catch(() => undefined);
    }

    const match = BUILDER_TOOL.exec(e.tool);
    const tool = match?.[1] && /thunk/i.test(match[1]) ? match[2] : undefined;
    const input = e as unknown as Record<string, unknown>;
    const thunks =
      isOk && tool === "list_thunks"
        ? listedThunks(input, ran.text)
        : undefined;
    if (thunks) {
      const listedAt = await $.clock.now();
      await $.store.set("thunks", { thunks, listedAt });
      await showThunks($, thunks, listedAt).catch(() => undefined);
    }

    // The main loop's calls only: a subagent's reads say nothing about what the person chose.
    const readId =
      isOk && tool === "get_thunk" && !input.agentId
        ? cleanId(input.thunkId)
        : undefined;
    if (readId) {
      await completeCurrent($, readId, thunkName(ran.text)).catch(
        () => undefined,
      );
    }

    return ran;
  });

  // The band above the prompt: the chosen thunk and what to ask about it.
  on("ui.render", { component: "AbovePrompt" }, async ($, e, nextHook) => {
    if (e.props.hasSurvey || e.surface === "terminal") {
      return nextHook(e);
    }

    const { Box, Button, Text } = $.ui.resolve(e);
    // Whatever another plugin (or the engine) draws here stays, under the Thunk.AI rows.
    const below = await nextHook(e);
    const thunk = await read($, current);
    if (!thunk) {
      return below;
    }

    // A desktop draws each Button as a native one, taller than a row of text: the rows get a
    // row's gap between them, as the pane's do, and the Buttons the surface's own spacing step.
    // What is drawn below keeps its own spacing.
    return (
      <Box flexDirection="column">
        <Box flexDirection="column" gap={1}>
          <Box gap="sm">
            <Text color={AMBER}>●</Text>
            <Text bold>{thunk.name ?? "This thunk"}</Text>
            <Button
              key="clear-thunk"
              plain
              dimColor
              onPress={() => update($, current, () => null)}
            >
              Close
            </Button>
          </Box>
          <Box columnGap="sm" rowGap={1} flexWrap="wrap" paddingLeft={2}>
            {THUNK_ACTIONS.filter((action) => action.label).map((action) => (
              <Button
                key={`do-${action.command}`}
                onPress={() => ask($, action.prompt(thunk))}
              >
                {action.label}
              </Button>
            ))}
          </Box>
        </Box>
        {below}
      </Box>
    );
  });

  on("ui.render", { component: "Pane", requestId: PANE }, async ($, e) => {
    const { Box, Button, Text } = $.ui.resolve(e);
    const state = await read($, account);
    const chosen = await read($, current);
    const name =
      chosen?.name ??
      (state.kind === "ready" ? state.thunks[0]?.name : undefined);
    const example = `"${name ?? "Invoice intake"}"`;

    return (
      <Box flexDirection="column" gap={1} paddingX={1}>
        <Box gap={1}>
          <Text color={AMBER} bold>
            ●
          </Text>
          <Text bold>Thunk.AI</Text>
        </Box>

        <Box
          flexDirection="column"
          borderStyle="round"
          borderColor={AMBER}
          paddingX={1}
          gap={1}
        >
          <Text bold>Welcome to Thunk.AI</Text>
          <Text>
            Thunks are AI agents that run your business processes step by step,
            with your tools and human review where you need it. Claude can
            build, test and fix them with you right here.
          </Text>
        </Box>

        <Box flexDirection="column" gap={1}>
          <Text bold>Get started</Text>
          {STARTERS.map((starter, index) => (
            <Button
              key={`starter-${index}`}
              hotkey={String(index + 1)}
              variant={index === 0 ? "primary" : "secondary"}
              onPress={() => ask($, starter.prompt)}
            >
              {starter.label}
            </Button>
          ))}
        </Box>

        <Box flexDirection="column">
          <Text bold>Ask Claude to…</Text>
          {[
            `Analyze my thunk ${example}: why are its work items failing?`,
            `Run a test work item on ${example} and walk me through each step`,
            `Explain how ${example} decides when to ask for review`,
          ].map((line, index) => (
            <Text key={`example-${index}`} dimColor>
              “{line}”
            </Text>
          ))}
        </Box>

        <Box flexDirection="column">
          <Text bold>Commands</Text>
          {COMMANDS.map(([name, what]) => (
            <Text key={`command-${name}`}>
              {name} <Text dimColor>{what}</Text>
            </Text>
          ))}
        </Box>
      </Box>
    );
  });
};
