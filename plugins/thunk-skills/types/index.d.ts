export type Thunk = {
  id: string;
  name: string;
  url: string;
  phase: string;
  folder: string;
};

// What the pane knows about the person's thunks: nothing yet (Claude has not listed them in
// this or an earlier session), or the last unfiltered list Claude ran and when.
export type Account =
  { kind: "unknown" } | { kind: "ready"; thunks: Thunk[]; listedAt: number };

// The thunk the person chose with a command: its id, its name, or both. A thunk they named that
// Claude has not listed has only what they typed, as `name`.
export type CurrentThunk = { id?: string; name?: string };

// A button's label and the request it sends.
export type Request = { label: string; prompt: string };

declare module "claude-code" {
  interface PluginState {
    "thunk-skills": {
      account: Account;
      current: CurrentThunk | null;
      guideRead: boolean;
    };
  }
}
