# Build an app with UI tools

How to build UI tools (custom tools whose result is an interactive page, a **view**) through the FDA MCP.
UI tools are in preview and are not available on every account. If you cannot add one, the user's account
does not have them yet; say so rather than building a workaround. The same is true if the articles below
are not found.

Read these help articles through the FDA MCP first:

- `build-an-app-with-ui-tools`: what a UI tool is, the shape of an app, patterns that work, the view API,
  limits, sharing and security.
- `design-views-for-the-web-and-chat`: making one view look right on a web page, as a chat card, full screen
  and on a phone.
- `example-app-pulse-crm`: a complete worked example.

## Build order

1. Create the thunk, usually as an MCP server thunk.
2. Add the database and its tables, and load sample rows.
3. Add the data tools. Shape each one for the screen that calls it: one read
   that returns what a screen needs, and one write per action a person takes.
   Set behavior hints on each (read-only, or changes data; the page that asks
   an End User to agree to a view lists the tools that change data from
   them), give each tool tests (see
   `testing-custom-tools`),
   and run them before you write a view.
4. Add the UI tool: its name, title, description, input schema, `source`, the
   tools it may call in `allowedTools`, and `chat`, how chat apps show it
   (`card+fullscreen` by default; see
   `design-views-for-the-web-and-chat`).
   Make every input optional unless the view cannot open without it, so a
   plain link to the view still works. The input names `_mode`, `_surface`,
   `_theme` and `_width` are kept for the page: a view never receives them,
   and adding one to a view's inputs is refused.
5. Read the reply. It carries a `previewUrl` and any problems found in the
   source. A save is refused for a source that cannot run in a view (an
   external script or stylesheet, a `<base>` element, or a source over the
   size limit). Warnings flag calls to tools that are not in `allowedTools`,
   allowed tools that are not tools of this thunk, links to views that do not
   exist, network calls, inline event handlers, an `<iframe src>`, a view that never calls
   `thunk.ready()`, a page sized to the screen, many colors set directly, and
   a link to the view itself with no `thunk.onParamsChanged`. Fix every
   warning before you go on.
6. Open the `previewUrl` in the browser you have (the Claude desktop app's
   browser pane, Codex Computer Use, or another browser tool) and click
   through every path: the first screen, each tab, each write, and each
   error. Then open the links in `chatPreviewUrls`, which show the view as a
   chat app's card, on a phone and full screen, in light and dark mode. Only
   the thunk's Owners and Admins can open a preview. It runs the view's tools
   the way trying a tool does, can call tools that are not published, and
   publishes nothing.

   To show the user the view in the conversation itself, preview
   the UI tool as a card, with its inputs. In a chat app that
   shows cards, such as the Claude desktop app, the view appears as a card,
   the way the chat app shows a published view, and the user can click
   through it there. Nothing is published, and the user does not need to add
   the thunk's own server to the chat app. The view's tools run the way
   trying a tool does, as in the preview link, and can change real data. A client that cannot show cards
   gets the preview link instead. The card stops working after eight hours;
   preview it again for a fresh one.
7. Fix what you find with small edits to the source (`sourceEdits`) rather
   than sending the whole document again, and open the preview again after
   each change.
8. When it works, share it (**Share the app** in `build-an-app-with-ui-tools`).
