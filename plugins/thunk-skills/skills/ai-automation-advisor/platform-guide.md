<!-- GENERATED, DO NOT EDIT: built from the Thunk.AI presentations. Edits here are overwritten and never committed; change the article in the source repository instead. -->

> Help articles bundled in this skill's folder: `advise-on-ai-automation` is `SKILL.md`; `examples-of-useful-thunks` is `scenarios.md`.

This file is longer than one read may return. A truncated read keeps the start and the end and
drops the middle. If you see a "truncated" notice, you already have this guide and the end of
the file: use the contents below to fetch only a dropped heading you still need. Each such read:
150 lines max. Do not page the whole file, and do not fetch several ranges in one turn. Slug
tables of help articles are an index — read 1–3 articles per task through the FDA MCP, one
article per call, not the whole table.

Contents (line numbers in this file):
- What the platform is: lines 65-96
  - What Thunk.AI is: lines 67-75
  - Three layers, plus the agents that work across them: lines 76-85
  - The enterprise requirements the platform is built for: CHARMS: lines 86-96
- The application model: lines 97-155
  - A thunk, concretely: lines 99-111
  - Steps are units of AI logic, and the control flow is not the AI's: lines 112-121
  - Inside a step: bindings make the context explicit: lines 122-131
  - Tools: the only way the agent acts: lines 132-147
  - Modularity: the parts are reusable: lines 148-155
- How work runs: lines 156-233
  - The agent loop, inside the AI Guardian: lines 158-166
  - Bounds on every run: lines 167-180
  - Long-running work: suspend and resume: lines 181-189
  - Choosing the model, at three levels: lines 190-204
  - Getting work in: lines 205-218
  - Reaching business systems: lines 219-226
  - Spending fewer tokens on the same answer: lines 227-233
- Security and deployment: lines 234-284
  - Deployment options: lines 236-245
  - Identity: who the AI is when it acts: lines 246-252
  - Identity: users, roles and keys: lines 253-263
  - Defending the agent: lines 264-275
  - Data protection and compliance: lines 276-284
- From prototype to production, and after: lines 285-337
  - Environments: lines 287-293
  - Versions and change control: lines 294-300
  - Testing: the intent, made executable: lines 301-313
  - Seeing what happened, at every level: lines 314-323
  - Agentic operation: lines 324-329
  - Where Thunk.AI is not the right tool: lines 330-337
- Why it is reliable: lines 338-578
  - The core question: what defines the intent of an agentic application?: lines 340-351
  - Our answer: the application model is THE representation of intent: lines 352-368
  - What AI reliability means: execution matched intent: lines 369-381
  - Four sources of divergence: lines 382-392
  - A better model fixes only part of one category: lines 393-405
  - Seven mechanisms across the three pillars: lines 406-419
  - Mechanism 1: Decompose — express the intent at the right granularity: lines 420-433
  - Mechanism 1: Decompose — deterministic control flow: lines 434-445
  - Mechanism 2: Constrain — what the LLM is allowed to say: lines 446-460
  - Mechanism 2: Constrain — what the LLM is allowed to do: lines 461-475
  - Mechanism 2: Constrain — what the LLM is allowed to know: lines 476-487
  - Mechanism 3: Determinize — take rule-following away from the LLM: lines 488-499
  - Mechanism 4: Verify — the AI Guardian checks every response: lines 500-515
  - Mechanism 5: Escalate — hand off instead of guessing: lines 516-529
  - Mechanism 6: Test and evaluate — the intent, made executable: lines 530-543
  - Mechanism 7: Operate and improve — agentic operation: lines 544-557
  - What the platform does for you, and what the designer controls: lines 558-578

From two of Thunk.AI's presentations for architects and technical evaluators. Where a help article says something different, the help article is right. Something marked "in preview" is not generally available: say so whenever you mention it.

## What the platform is

### What Thunk.AI is

Thunk.AI is a broad platform for building, running and managing **agentic applications**: custom applications that carry out a business process with a mix of deterministic logic and AI judgment. It is the common runtime of a token-powered operating system for enterprise applications.

- An application is a **thunk**. Its definition, the **application model**, is declarative: it says *what* the process is, not *how* the runtime carries it out.
- A thunk is built in an **agentic design environment**, by a process owner working with an AI agent, or by a **Forward Deployed Agent** (Claude or Codex, connected through the Builder MCP).
- A thunk runs on an **execution runtime** built for repeatability: a workflow engine that moves each work item through the plan, and an agent harness, the **AI Guardian**, that runs every AI step.
- It is deployed as a **private instance**, in the customer's own cloud tenant if they want it, on Kubernetes, with any frontier model.

### Three layers, plus the agents that work across them

| Layer | What it is | What it guarantees |
| --- | --- | --- |
| **Application model** | The declarative definition of a thunk: Workflow Plan, schematized work-item state, AI Instructions, tools, content, people, tests | The intent is explicit, typed and checkable |
| **Design environment** | The web app and its design-time AI agent, plus the Builder MCP / HTTP API for Forward Deployed Agents | The intent is written down well: suggestions, Workflow Review, tests |
| **Execution runtime** | The workflow orchestration and state engine, and the AI Guardian harness | Each run stays inside the intent |

Every layer reads and writes the same artifact, the application model. Nothing important lives in hidden glue code.

### The enterprise requirements the platform is built for: CHARMS

| Tenet | What it means here |
| --- | --- |
| **Compliance** | Data is not used to train models; runs entirely in your tenant if required; policy documents steer and check the agents; role-based access; SOC 2 Type II and ISO 27001 |
| **Human-in-the-loop** | Steps can be assigned to people or AI; approval gates; the AI can ask a person and wait; a person can reassign work |
| **Automation with integration** | Work starts from email, webhooks, forms, APIs, schedules and data changes; the AI acts in business systems through tools |
| **Reliability** | Correctness, process conformance, consistency and scope, made measurable by tests (see the reliability guide) |
| **Modularity** | Model choice per task; reusable AI tools, structure types, content folders and connections; thunks that call other thunks |
| **Security** | Instructions separated from content; every input and tool output checked for injection; no privilege escalation |

## The application model

### A thunk, concretely

| Element | What it is | Engineering analogue |
| --- | --- | --- |
| **Workflow Plan** | Ordered steps, each with AI Instructions, conditions and an assignee (AI or person) | A state machine / workflow definition |
| **Work item** | One case moving through the plan (an invoice, a ticket, an adverse-event report) | A workflow instance |
| **Workflow state** | Typed properties every work item carries: name, description, type, allowed values, required flags | A schema for the instance's state |
| **AI Instructions** | Per step: guidance (directions, examples), context (bound input properties), constraints (tools, outputs) | A function's body, signature and permissions |
| **AI Tools** | Built-in libraries, connections, and custom tools (AI, code, API, database, template, lookup) | The functions the step may call |
| **Content Folders, Databases** | Curated documents (searched by RAG) and the thunk's own tables | Reference data and a scoped data store |
| **People and roles** | Owner, Admin, Participant, End User | Access control |
| **Tests** | Test work items with rule and AI-graded assertions | The test suite |

### Steps are units of AI logic, and the control flow is not the AI's

- **Step Run Condition** — a step runs only when the work item's values match the condition.
- **Step Finish Condition** — the step cannot finish until the condition holds, optionally with AI checks.
- **Required to start / Required to finish** — empty required inputs keep a step from starting; empty required outputs keep it from finishing.
- **Scheduled steps** — a timer re-runs a step on every work item sitting at it, filtered by a query.
- **Routers** — a stable inbound address that sends requests to the right thunk.

The workflow engine, not the model, decides which step runs next.

### Inside a step: bindings make the context explicit

A step sees only what it is bound to.

- **Input bindings** — the properties the step may read. Some inputs can be read but not changed (the original request stays as it arrived).
- **Output bindings** — the properties the step is expected to fill in. The tool the agent uses to record results is *generated from the output schema*, so every write is type-checked.
- **Tool I/O mapping** — large values flow straight between work-item properties and a tool's inputs and outputs, without the model copying them through a tool call.

Steps share nothing except work-item state. There is no shared transcript to leak attention across.

### Tools: the only way the agent acts

| Kind | What it is | Typical use |
| --- | --- | --- |
| **Built-in libraries** | Web search, documents, spreadsheets, email, conversations, files | General capabilities, enabled per step |
| **Connections** | Google Workspace, Microsoft 365 / SharePoint, SQL databases, REST APIs (OpenAPI), any MCP server | Business systems |
| **Custom AI Tool** | A self-contained piece of AI logic with its own instructions, tools and typed inputs and outputs | One judgment, reused by several steps |
| **Custom Code Tool** | A JavaScript function in a sandbox, with typed input and output, able to call other tools | Rules, calculations, parsing: same input, same answer |
| **Custom API Tool** | A configured HTTP call, with OAuth | One endpoint of a system with no connector |
| **Custom DB Tool** | A configured query against a database connection | A fixed lookup or update |
| **Document Template Tool** | A document filled from a fixed template | Letters, reports, forms |
| **Spreadsheet Lookup Tool** | Matching rows from reference data, filtered by chosen columns | Price lists, code tables |
| **Tool Wrapper** | A narrower version of a library or connection tool, with some arguments fixed | Least privilege |

Every tool has a strict input schema. A step can use only the tools it was given, and a tool can be offered only when the work item's values say it applies.

### Modularity: the parts are reusable

- **Custom tools** are thunk-level entities that any step, or any other custom tool, can call.
- **Structure Types** define a shape once (an address, a line item) and reuse it across properties and thunks.
- **Plug-in connections and reusable thunk interfaces** let one thunk use another's tools.
- **MCP export** publishes a thunk's tools as an MCP server, so another thunk, or an external AI client, can call them.
- **Copy with provenance** — a copied thunk records what it was copied from.

## How work runs

### The agent loop, inside the AI Guardian

- **Strict tool calling.** The model can respond only by calling a tool it was given, with arguments that match the tool's schema. Free text is not accepted.
- **Several tool calls per turn.** When the model emits several calls in one response, the loop keeps and runs them all.
- **Explanation on every call.** Each call carries why the agent is making it and where its information came from.
- **Checkpointing.** Results are written to typed properties as the agent goes, or at the end, by setting.
- **Validation and feedback.** Bad arguments, type violations and failed checks are returned to the model to correct in the same run.
- **Explicit exit.** The loop ends by concluding, asking a person, reporting an error, waiting (for a reply, a tool, an approval or a schedule), or hitting a limit.

### Bounds on every run

| Bound | Default | What happens |
| --- | --- | --- |
| Tool calls per step run | 25 | The agent is told to conclude |
| Wall-clock time per run | 5 minutes | The agent is moved to concluding mode. Waiting between runs (for a reply, a tool) is free |
| Per LLM attempt | 120 seconds, retried within the run's deadline | A stuck call is cut and retried |
| Nested AI logic depth | 20 levels | The innermost tool reports an error and the chain unwinds |
| Code sandbox | 16 MB heap, 4 min CPU, 15 min wall clock, 50 tool calls | The script fails with a named limit |
| Parallel tasks, tool result size, file size | Set per thunk in Resource Limits | Downstream systems aren't overwhelmed |
| Status loops | — | A workflow whose statuses would cycle forever is detected and paused |

Several limits can be raised per thunk by operations without a deploy.

### Long-running work: suspend and resume

Some tools finish minutes or days later: a reply to an email, a nested custom AI tool, a durable code tool, a person's approval.

- The tool's `start` returns *deferred* with a callback. The loop exits without concluding; the step parks in **Waiting on tool**.
- When the result arrives, it is appended as the real tool result and the **same step resumes**.
- What changed on the work item while the run was parked is delivered to the agent through its **agent inbox** on resume.
- **Durable code tools**: a code tool that awaits a long-running tool parks too. On resume the script re-runs from the top and completed tool calls are replayed from its journal, so the isolate never has to survive the wait.

### Choosing the model, at three levels

| Level | Set where | Applies to |
| --- | --- | --- |
| Account default | Account settings, per environment | Anything not set below |
| Thunk default | The thunk's AI Settings | Five kinds of AI work: running steps, planning, security checking, building custom tools, grading test assertions |
| Step override | A step's AI Instructions | That step's execution model |

Custom AI tools carry their own model choice too.

- **Bring your own keys.** A team owner or admin registers a provider credential once; it is stored encrypted and mirrored into the gateway. Rotating a key is one edit.
- **In-tenant models.** A private instance can use models hosted in the customer's own tenant (for example Claude on AWS Bedrock).
- **Model certification.** Every model is certified against the platform's test categories (agent loop and tool execution, workflow and routing, data operations, security and prompt injection, edge cases) before customers can choose it.
- **Changing models.** Force the new model on test work items, compare pass rate, cost and time, then switch.

### Getting work in

| Channel | How it works |
| --- | --- |
| **Email** | Each thunk can have its own inbound address; messages create or update work items, routed by AI and by rules |
| **Webhooks and shared forms** | A configured endpoint or form creates work items |
| **Workflow REST API** | Create and query work items programmatically |
| **Convo API** | A conversational interface to a thunk, for end users or other systems |
| **OpenAI-compatible chat API** | A raw chat completion against a model the thunk may use, without handing out the gateway key |
| **Router** | One stable inbound address that sends requests to the right thunk |
| **Schedules and data changes** | Scheduled steps, imports, and edits to a work item |

Bulk work (an import of hundreds of rows, reindexing a folder) is admitted in bounded batches per thunk, so a burst doesn't flood the workers.

### Reaching business systems

- **MCP client** — any MCP server, over Streamable HTTP or SSE, with OAuth. Tool schemas are made **strict** where the schema allows it, so the model cannot send malformed arguments even to a third-party tool.
- **REST APIs** — from an OpenAPI spec or configured by hand; OAuth 2.0 authorization code (with PKCE) and client credentials.
- **SQL databases** — through a database connection and the Custom DB Tool.
- **Google Workspace and Microsoft 365** — files, mail, calendars, SharePoint, through delegated connections.
- **Credentials follow the thunk.** Connections resolve from the thunk owner's account, so a thunk moved into a shared Testing or Production environment keeps working without reconfiguring.

### Spending fewer tokens on the same answer

- **Code tools** for anything a rule can decide.
- **Decision models** for closed-set judgments (in preview).
- **Tool result caching** — a custom AI or code tool whose author opts in can have its result re-served to later rows or steps of the same thunk, within a freshness window, never across an authorization boundary and never for a tool that changes state.
- **Smaller models** — in the benchmarks, the gap between models shrinks on Thunk.AI, so a cheaper model often does the job.

## Security and deployment

### Deployment options

| Option | Who runs it | Where |
| --- | --- | --- |
| **Public multi-tenant** | Thunk.AI | app.thunk.ai |
| **Private instance, single tenant** | Thunk.AI | A dedicated cloud tenant managed by Thunk.AI |
| **Private instance, on-tenant** | The customer, with Thunk.AI support | The customer's own GCP, Azure or AWS tenant, or a Kubernetes-capable data center |

A private instance is the whole stack: application services, database, broker, model gateway, vector store and observability, all inside the tenant. Model traffic can stay in the tenant too, with in-tenant models.

### Identity: who the AI is when it acts

- **The AI runs as the thunk's owner.** Every tool call uses the owner's identity, or the credentials the owner configured for that connection. There is no privileged mode and no way for an agent to escalate.
- **Least privilege by configuration.** Tool configuration, Tool Wrappers and tool constraints narrow what each step can do, without needing fine-grained permissions in the target system.
- **End users act as themselves where it matters.** An end user's request can call a tool with *their own* delegated credential (on-behalf-of), with consent, instead of the owner's.
- **Forward Deployed Agents act as their user, with less.** Org admins and thunk owners can limit what an FDA may read, change, run or create, by thunk and by lifecycle stage; Production thunks are locked against FDA edits by default.

### Identity: users, roles and keys

| Mechanism | What it does |
| --- | --- |
| **SSO** | Any OIDC identity provider on a private instance; Google and Microsoft on the public service |
| **SCIM 2.0** | Users and groups provisioned and deprovisioned from Entra ID or Okta |
| **Group sync** | Directory groups mapped to roles, pulled from Microsoft Graph |
| **Thunk roles** | Owner, Admin, Participant, End User. End users reach a thunk only through its published interfaces (Convo API, MCP endpoint, email) |
| **API keys** | Per thunk (`thk_`), per account (`acc_`, for the Builder API), per end user (`etu_`); HMAC, revocable, with optional expiry |
| **OAuth** | Delegated connections to Google and Microsoft; generic OAuth clients for any API or MCP server; OAuth 2.1 for external clients of a thunk's own MCP endpoint |

### Defending the agent

| Threat | Defense |
| --- | --- |
| **Prompt injection in inputs** | *Detect and block dangerous content in workflow inputs* — AI reads a step's inputs before it starts; a flagged step waits for a person |
| **Prompt injection in tool results** | *Detect and block dangerous content in tool outputs* — every untrusted tool result is checked before the agent sees it. Only the platform's own content is marked trusted |
| **Instructions disguised as data** | Instructions come only from the application model and the Compliance Policies folder; data is fenced as untrusted when shown to the model |
| **Server-side request forgery** | Every fetch to a user-configured URL is checked at DNS time and again at connect time; private ranges, cluster services and cloud metadata are blocked, with a response size cap |
| **Hostile code** | Code tools run in isolated V8 sandboxes with heap, CPU, wall-clock and tool-call limits, a fresh sandbox per call |
| **Runaway autonomy** | Tool-call limits, time limits, approval gates, loop backstops |
| **A separate checker** | Security checks run on a separately configurable model (the thunk's *checking* model) |

### Data protection and compliance

- **No training on your data.** Instructions and content are not used to train models; enterprise customers are encouraged to hold their own provider contracts and keys.
- **Sensitive data hidden in the UI** — chat messages and marked fields are concealed until a person chooses to show them.
- **Data retention** — when inactive work items finish, how long finished ones are kept, how long deleted ones stay recoverable.
- **GDPR deletion** — users can be soft-deleted, then permanently deleted.
- **Traceability** — every model call, tool call (with arguments, results and explanation) and definition change is recorded.
- **Certifications** — SOC 2 Type II, ISO 27001.

## From prototype to production, and after

### Environments

- A **resource environment** (for example Prototype, Testing, Production) carries the models a thunk may use and its own gateway access key, so spend is tracked per environment.
- A thunk moves between environments; its connections follow it, because they resolve from the owner.
- **Environment compatibility review** checks a thunk before it moves: are its models available in the target environment?
- Admins see each environment's traffic, spend and failures in the gateway console.

### Versions and change control

- **Every definition change is versioned.** Each update to a thunk, a step, a property or a tool writes a history row in the same transaction. Any version can be restored, and the restore is itself a new version.
- **Work log** — what changed and why, written by people and by agents (the Builder MCP requires every edit to be wrapped in a work-log entry).
- **Workflow Review** — a static review of the plan and instructions that flags design problems before they fail in production (for example, steps that retry actions with side effects).
- **Copy provenance** — try a change on a copy, compare, then apply.

### Testing: the intent, made executable

| Capability | What it does |
| --- | --- |
| **Test work items** | Inputs plus assertions: deterministic rules, and AI-graded assertions for what a rule can't express |
| **Suggest from this row** | Turn a good run into a test |
| **Test-replay mocking** | Record a side-effecting tool's output once, replay it on test runs |
| **Skip for test work items** | Keep a step's side effects out of test runs |
| **Test Mode** | Treat every work item as a test while exercising the thunk by hand |
| **Simulated user** | Test a conversational thunk with no person at the keyboard |
| **Tool unit tests** | Automated tests for custom code and AI tools |
| **Scheduled test runs and run reports** | The suite on a timer, with pass rates over time |

### Seeing what happened, at every level

| Level | Tool | Answers |
| --- | --- | --- |
| **One run** | Step diagnostics, tool call history | Every model call and tool call, with arguments, results, explanation, time and cost |
| **One failure** | *What went wrong?*, *Why so long?* | AI analysis of a failed or slow run |
| **One thunk** | Monitor pane: errors, token costs, volume, time analysis, Activity Analysis, reports | Where it fails, what it spends, how consistent each step is |
| **The whole instance** | Gateway console (private instances) | Spend and failures by environment and model |
| **The platform** | Langfuse traces; Grafana, Loki, Tempo, Mimir; OpenTelemetry traces end to end | What operators need to debug the platform |

### Agentic operation

- **Step Verifier** (in preview) — a thunk's standing operations agent reviews recent runs on a schedule and files an issue for each problem.
- **Report automation** — scheduled reports from work items.
- **Forward Deployed Agent** — "every morning, troubleshoot the last five errors on this thunk and tell me what you fixed." It works on the same application model through the Builder MCP, and can try every change on a copy first.

### Where Thunk.AI is not the right tool

- **The agent is your product.** If its behavior is your competitive IP, build it in code.
- **One-off, open-ended tasks.** A chat assistant is faster when there is no repeated process to hold to.
- **Pure data pipelines.** Moving data between systems with no judgment needed is ETL, not an agentic application.
- **Sub-second interactive latency.** A multi-step workflow takes seconds to minutes; the reliability costs time and tokens.
- **Stateless microservice-scale throughput.** Thunk.AI is built for business processes with work items, not for millions of requests per second.

## Why it is reliable

### The core question: what defines the intent of an agentic application?

Every agentic application has an intent: what it should do, with what information, with which actions, and what a correct result looks like. Where does that intent live?

| Approach | Where intent lives | The problem |
| --- | --- | --- |
| One big prompt | A block of prose | Intent is ambiguous, untyped, and can't be checked |
| Code-first agent frameworks | Spread across prompts, graph code, glue code and tool code | Intent is commingled with implementation; no one place says what "correct" is |
| Planning at runtime | Re-derived by the model on every run | Intent changes from run to run |

In each case there is nothing stable to hold the execution to.

### Our answer: the application model is THE representation of intent

Not a representation of intent. *The* representation.

**It is declarative: the intent is not the implementation.** The application model says *what* the application must do, with what information and what actions, and what a correct result looks like. It says nothing about *how* the runtime carries that out.

A thunk's application model states, in one place:

- **Workflow Plan** — the stages of the process, the AI Instructions for each step, and the conditions under which each step runs and finishes
- **Workflow state** — the schematized properties a work item carries: names, descriptions, types, allowed values, what is required
- **Content** — the Content Folders and Databases the agents may draw on
- **AI Tools** — the tool libraries, connections and custom-built tools each step may use
- **Human-in-the-loop settings** — who approves what, and when
- **Tests** — examples of the intent: concrete inputs, and the outcomes the application must produce for them

The intent is **not commingled with low-level implementation**. How a tool is implemented, which model runs a step, and how the runtime orchestrates the steps are separate from what the application is supposed to do.

### What AI reliability means: execution matched intent

**Measuring AI reliability means verifying that runtime execution matched the intent.**

A workflow runs repeatedly, on similar but different inputs. Execution matches intent when it shows:

1. **Correctness** — it achieves the intended outcome on each work item
2. **Process conformance** — it follows the intended process on each work item
3. **Consistency** — it acts the same way on the same or similar inputs
4. **Scope** — where inputs vary beyond what the intent spells out, it makes a sound decision, including handing the work to a person

This is only measurable because the intent is explicit. A test asserts against properties the schema defines; a run is reviewed against the step it was supposed to perform.

### Four sources of divergence

| Category | What goes wrong |
| --- | --- |
| **Design errors** | The intent itself is incomplete or inconsistent: unclear instructions, missing or inconsistent context or tools |
| **Data errors** | Wrong or missing information in the inputs, the context, or tool results |
| **Scope errors** | Inputs or tool results that don't behave the way the design expects |
| **Execution errors** | The LLM errs, the platform errs, or a tool invocation fails |

Design errors are a gap between the intent you hold and the intent you wrote down. The other three are execution departing from the intent you wrote down.

### A better model fixes only part of one category

- A stronger model reduces LLM errors. It does nothing about unclear instructions, bad input data, unexpected inputs, or a tool that fails.
- And LLM errors compound. A run makes many decisions: which tool to call, with what arguments, what to record, when to finish. Each open-ended decision is another chance to drift from the intent.

There is no silver bullet. Thunk.AI takes a **defense-in-depth** approach:

- reduce how many open decisions the LLM makes,
- narrow each one,
- check each one,
- hand the rest to a person,
- and test the whole application against the intent before and after it goes live.

### Seven mechanisms across the three pillars

| Mechanism | What it does | Pillar |
| --- | --- | --- |
| 1. **Decompose** | Express the intent at the right granularity | Build |
| 2. **Constrain** | Narrow what the LLM can say, see and do | Build → Execution |
| 3. **Determinize** | Take rule-following away from the LLM | Build → Execution |
| 4. **Verify** | Check every response against the intent at runtime | Execution |
| 5. **Escalate** | Hand off instead of guessing | Execution |
| 6. **Test and evaluate** | Prove the intent is met before shipping and on every change | Build → Operation |
| 7. **Operate and improve** | Watch live runs against the intent and correct drift | Operation |

Each mechanism catches failures the others miss.

### Mechanism 1: Decompose — express the intent at the right granularity

*Principles: static planning, minimal granularity*

The broader the instructions and the context an LLM has to interpret, the more its results vary. So the intent is broken into small units, each configured for the amount of autonomy and agency it needs.

- **Workflow Plan steps** — one stage of work per step, with a short title and a clear description. A gate is its own step. → *process conformance*
- **AI Instructions per step** — four elements: steering (directions and examples), grounding (the input it sees), agency (the tools it may use) and validation. → *correctness, consistency*
- **Input and output bindings** — bindings are the only context steps share; a step sees only the properties it is bound to. → *removes attention spread across irrelevant context*
- **Custom AI Tools** — a self-contained piece of AI logic with its own instructions and tools, reused by several steps. → *one judgment per unit*
- **Structure Types, reusable thunk interfaces, plug-in connections** — the same shape and the same part, defined once. → *consistency across thunks*

Finer granularity gives a more specific process; coarser granularity gives more flexibility. The designer chooses per step.

### Mechanism 1: Decompose — deterministic control flow

Routing and gating decisions are taken out of the LLM's hands where the intent can state them.

- **Step Run Condition** — a step runs only when a work item's values match the condition. The workflow doesn't depend on the AI deciding whether a stage applies.
- **Step Finish Condition** — the step can't proceed until its condition holds, optionally with AI checks.
- **Required to start / Required to finish** — a step doesn't run while a required input is empty, and doesn't finish while a required output is empty.
- **Scheduled steps** — recurring work runs on a timer with a Query Filter, not on the AI remembering.
- **Workflow orchestration** — the runtime's workflow orchestration and state management engine moves work items between steps; the AI never decides the overall control flow.

→ *process conformance, consistency*

### Mechanism 2: Constrain — what the LLM is allowed to say

*Principle: maximal constraints*

The broader the set of possible responses, the more they vary.

- **Strict tool calling** — the LLM can respond *only* by calling one of the tools it was given. Free text, one of the largest sources of randomness, is not allowed.
- **Schematized state** — every property has a meaningful **name**, a **description**, a **type** and **type constraints**. The tool that records results is generated from that schema, so the schema constrains every write.
- **Fixed lists of allowed values** — for a category, status, flag or code, including list properties. Misspelled and invented values become impossible.
- **Range and length constraints** — min, max and maxLength are enforced on the agent's writes.
- **Inputs a step can read but not change** — the original request stays as it arrived.
- **Strict schemas for Conclude and MCP tools** — even third-party MCP tools are made strict where their schema allows it.

→ *consistency, correctness*

### Mechanism 2: Constrain — what the LLM is allowed to do

*Principle: minimal capability*

The agent interacts with the world only through tools, so the tools define what it can do.

- **Tool configuration per step** — enable only the libraries and tools a step needs. Once reliability is good on the test set, lock the tools down.
- **Conditional tool availability** — a tool is offered only when the work item's values say it applies.
- **Tool constraints** — limit how a tool may be used, for example web search constrained to `site:acme.com`.
- **Tool Wrapper** — a narrower, repeatable version of a library or connection tool, with some arguments fixed.
- **Map I/O** — map large work-item values straight onto a tool's inputs and outputs, so the agent never copies them through a tool call. → *removes transcription errors*
- **Resource limits** — cap parallel tasks, tool result size and file size so downstream systems aren't overwhelmed.

→ *process conformance, correctness*

### Mechanism 2: Constrain — what the LLM is allowed to know

Grounding the agent in curated, scoped information instead of the model's general knowledge.

- **Content Folders** — curated documents, searched through a generated tool, enabled only on the steps that need them.
- **Compliance Policies folder** — the policies that guide and constrain the work.
- **Databases** — the thunk's own tables, with keys, read-only tables and row owners, read and updated through generated tools.
- **Spreadsheet Lookup Tool** — matching rows from reference data, filtered by the columns you choose.
- **Defaults for unknown values** — output state and tools steer toward a meaningful "not known" value instead of a low-confidence guess.

→ *correctness; guards against data errors*

### Mechanism 3: Determinize — take rule-following away from the LLM

If the intent is a rule, an LLM should not be reinterpreting it on every run.

- **Custom Code Tool** — a JavaScript function in a secure sandbox. Same inputs, same answer, every time; usually the fastest and cheapest option too.
- **Decision models** *(in preview)* — a custom AI tool that answers a closed-set question (yes/no, pick one) can be answered by a single decision-model request instead of an agent loop.
- **Document Template Tool** — the same kind of document, filled from one fixed template.

**In the ICSR benchmark this was the largest single factor.** Most of the single step's missed decisions were readings of the written triage rules that the Thunk.AI design's code tool settles: matching a misspelled product name to the right product, checking every suspect product's label, and deriving seriousness from recorded facts instead of from the reporter's wording.

→ *consistency, correctness*

### Mechanism 4: Verify — the AI Guardian checks every response

*Principles: explanation, checkpointing, verification*

The **AI Guardian** is the high-reliability agentic harness in the execution runtime. It runs the AI agent for every workflow step and every nested tool call (such as a Custom AI Tool), and sits between the agent and the LLM.

- **Every autonomous decision is verified before it is committed.**
- **Every agentic action is verified before it is executed.**
- **Every non-deterministic action is verified after it is executed.**

How:

- **Explanation on every tool call** — the LLM must say why, and where the information came from. This aligns the immediate response with the plan, keeps later responses on track, and gives reviewers the reasoning.
- **Checkpointing** — the agent records partial progress in schematized state as it works, so its progress is visible and constrained by the schema. *When the AI saves results* is a setting.
- **Validation** — tool arguments, tool results and workflow inputs are checked against the typed schema, and against the natural-language descriptions the designer wrote. Failures are fed back to the LLM to correct.

### Mechanism 5: Escalate — hand off instead of guessing

An LLM tends to try to meet the request even when it lacks the information to. The intent says when a person decides instead.

- **Human approval gates** — Draft, start and completion approvals, thunk-wide or per step.
- **Step assignment** — each step says who its human agents are.
- **Approval of conversation replies** — the agent doesn't answer an external conversation without approval.
- **Ask the user / Pause for a person** — built-in ways for the agent to end a run and wait.
- **Failed input checks** — a step whose inputs fail a Guardian check posts what's wrong and waits; the item appears in **Waiting on me**.

Failing safely is part of reliability: a run that stops and asks has matched the intent; a run that silently records a wrong answer has not.

→ *scope*

### Mechanism 6: Test and evaluate — the intent, made executable

Tests are the most direct way to verify that execution matches intent: each one states an outcome the intent requires and checks whether a run produced it.

- **Evals (automated tests)** on test work items:
  - **Rules** — deterministic checks on property values
  - **AI-evaluated assertions** — for outcomes a rule can't express
  - **Suggest from this row** — turn a good run into a test
  - **Run reports** — pass rates across the suite, over time
- **Simulated user** — test a thunk that talks to people with no person at the keyboard, and assert how the conversation ended.
- **Testing custom tools** — automated tool tests for custom-built tools.
- **Manual testing** — test mode, re-running a step, firing a schedule on demand.
- **Skip this step for test work items** — keep side effects out of test runs.

### Mechanism 7: Operate and improve — agentic operation

Live work keeps being compared against the intent, and every correction is made to the intent.

- **Monitor pane** — errors, timing, token costs, and reports from the work items.
- **Step Verifier** *(in preview)* — the thunk's standing operations agent reviews recent runs on a schedule and files an issue for each problem it finds.
- **Workflow Review** — a static analysis of the workflow configuration and step instructions that catches design issues before they cause production failures.
- **Versioning** and **improve a live thunk safely** — change the intent with the test suite as the guard, and roll back if needed.
- **Move a thunk to a new AI model** — per-step model choice, re-run the tests, switch.
- **Work log** — what changed in the thunk and why, for Owners and Admins.
- **Forward Deployed Agent** (a plugin for Claude or Codex) — analyzes runs, files issues, and proposes and tests changes to the same application model.

→ *all four reliability outcomes, sustained over time*

### What the platform does for you, and what the designer controls

**Automatic in every thunk**

- Strict tool calling; no free-text responses
- Explanation on every tool call
- Validation against the schema; failures fed back for correction
- Orchestration of steps and state, with loop backstops (the workflow orchestration and state management engine)
- Every step and nested tool call run inside the AI Guardian (the high-reliability agentic harness)
- Tool calls only to the tools a step was given

**The designer's choices**

- How finely to divide the work into steps
- Property names, descriptions, types, value lists, required settings
- Which tools each step can use, and when
- Which rules become code tools
- Guardian checks, error policy, human approval gates
- The test suite

The design environment's AI agent and the Forward Deployed Agent help make each of these choices, following the same guidance.
