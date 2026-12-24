<!-- GENERATED, DO NOT EDIT: built from the Thunk.AI presentations. Edits here are overwritten and never committed; change the article in the source repository instead. -->

> Help articles bundled in this skill's folder: `advise-on-ai-automation` is `SKILL.md`; `examples-of-useful-thunks` is `scenarios.md`.

This file is longer than one read may return. A truncated read keeps the start and the end and
drops the middle. If you see a "truncated" notice, you already have this guide and the end of
the file: use the contents below to fetch only a dropped heading you still need. Each such read:
150 lines max. Do not page the whole file, and do not fetch several ranges in one turn. Slug
tables of help articles are an index — read 1–3 articles per task through the FDA MCP, one
article per call, not the whole table.

Contents (line numbers in this file):
- Where applications are heading: lines 48-149
  - The idea in brief: lines 50-60
  - The New Way: Four of the Five Crews Are Tokens: lines 61-72
  - The New Way: An Application Is Its Intent, Not Code: lines 73-90
  - The New Application: Skills, Tools and Workflows: lines 91-102
  - Where Thunk.AI fits: lines 103-116
  - A day in the life of one application: lines 117-129
  - Two Modes of AI Work: lines 130-139
  - Requirements for "Application Mode" AI: lines 140-149
- Choosing what to automate, and with what: lines 150-260
  - Every decision scales with tokens or with headcount: lines 152-161
  - Problems: reinvent the process, don't grease it: lines 162-174
  - Technology: a few platforms, each hosting one kind of asset: lines 175-186
  - Three tests for any platform: lines 187-196
  - Reliable execution is the gating test: lines 197-216
  - What to demand of the common runtime: lines 217-229
  - Questions to ask any vendor: lines 230-241
  - Six Challenges Limiting Enterprise AI Adoption: lines 242-251
  - The Value of an AI Application Platform: lines 252-260
- Who does what, and which decisions people keep: lines 261-296
  - Who does what: lines 263-273
  - The gates people keep: lines 274-287
  - Building the team's skills: lines 288-296
- Running a transformation, and managing its risk: lines 297-359
  - Prove it fully in two transformations, then repeat: lines 299-311
  - The path for each process: lines 312-323
  - Measuring success: lines 324-338
  - The risks, and how to manage them: lines 339-350
  - What not to do: lines 351-359
- Processes other teams start with: lines 360-379
  - Thunk.AI in Action: Enterprise Workflows: lines 362-370
  - The Full Suite: lines 371-379

From Thunk.AI's presentations for IT and business leaders: how to choose, organize, run and govern a move to agentic automation. Put the ideas in your own words for the leader in front of you.

## Where applications are heading

### The idea in brief

An enterprise's applications are moving from **code that people build, run and use** to **intent that people steer and agents build, run and use**. The cost is paid in tokens, not headcount.

Four ideas get us there:

1. **Token-powered applications.** Four of the five crews that build and run an application are AI agents. A person steers.
2. **An application is its intent.** What is unique about an application is what it should do. Everything else belongs in a shared platform.
3. **Every employee has a personal agent.** People stop learning each application's screens. Their agent uses the applications for them.
4. **The token-powered enterprise.** Put together, the applications run on one **token-powered operating system** that scales with tokens, not headcount.

### The New Way: Four of the Five Crews Are Tokens

(Diagram: Only the product designer is still a person; the other four crews are replaced by work done with tokens.)

- **A person steers** what the application should be: its purpose, its rules, and whether the result is right.
- **Agents build it**: design the steps, write the tools, write the tests.
- **Agents run it**: carry out every case, end to end.
- **Agents manage it**: watch for errors, diagnose them, fix them.
- **Agents use it**: employees reach it through their own agent.

This depends on choosing platforms that make each of those possible. Most do not.

### The New Way: An Application Is Its Intent, Not Code

(Diagram: Applications are small peaks of intent above the waterline; below it is one autonomous platform shared by every application.)

- **Above the waterline:** the application. What it should do and the logic that is specific to it, and nothing else.
- **Below the waterline:** what every application shares, built once and managed by the platform:

| Shared capability | What it does for every application |
| --- | --- |
| **Application model** | A declarative, typed way to write down the intent |
| **Reliable runtime** | Runs every case so that what happens matches the intent |
| **Testing and evaluation** | Turns the intent into checks that run on every change |
| **Monitoring and self-repair** | Finds failures and helps fix them |
| **Governance and audit** | Who may do what, and a record of what was done |
| **Interface for agents** | Lets agents build, run, use and manage the application |

**The test for a platform:** the most in common across N applications, and the least custom work for each.

### The New Application: Skills, Tools and Workflows

| Part | Lives on | What it is | Example request |
| --- | --- | --- | --- |
| **Skills** | The employee's agent | How to do a kind of work | "Summarize a protocol." "Prep my quarterly review." |
| **Tools** | IT's side | Answer or act, right now | "What's my leave balance?" "Book a meeting with Sam." |
| **Workflows** | IT's side | Run the organization's processes, with approvals and a record | "Approve this invoice." "Onboard a new hire." |

These are built on what the enterprise already runs: ServiceNow, Workday, Veeva, Databricks, SharePoint and the rest. The systems of record stay. What changes is who operates them.

**How Thunk.AI delivers this today:** a thunk can publish itself as an MCP server: its custom tools, its document search, and a workflow-request tool that starts a case. The same export can be downloaded as a **Claude plugin**, which bundles that MCP server with a **skill** that tells the employee's agent how to use it. The employee installs the plugin; their agent can now use the application.

### Where Thunk.AI fits

Thunk.AI is the **business logic and applications** layer of the token-powered operating system: the common runtime for token-powered applications, and the skills, tools and workflows it publishes to employees' agents.

It does not replace the systems of record or the content stores. It connects to them.

| OS layer | Thunk.AI's role |
| --- | --- |
| Employees and their agents | Reaches them: MCP export, Claude plugins with a skill, chat, email, forms |
| Skills, tools and workflows | Builds and publishes them: each thunk's tools and its workflow-request tool |
| Common runtime | **Is it**: the application model, the workflow engine, the AI Guardian, testing, monitoring, governance |
| Data and content systems | Connects to them through connections and tools; keeps documents in content folders |
| A few people steering | Gives them the gates: approvals, human steps, Workflow Review, tests |

### A day in the life of one application

An illustrative scenario, not a customer case. Every capability in it exists today.

1. **A process owner states the intent:** "When an employee asks for an employment-verification letter, check their record in the HR system, draft the letter from the approved template, and send it once HR has approved anything unusual."
2. **The Forward Deployed Agent builds the thunk:** the Workflow Plan, the HR-system tool, the template tool, the approval step, and tests that cover the normal and unusual cases. It runs the tests and fixes what fails.
3. **The owner reviews it**: the Workflow Review findings and the test results. Then they move it to the production environment.
4. **The thunk publishes a plugin.** Employees install it; their agent now knows how to ask for a letter.
5. **An employee asks their agent** for a letter. The agent calls the thunk's workflow-request tool. The runtime runs the case; an HR person approves the one unusual request.
6. **Overnight, on a schedule the owner set up, the Forward Deployed Agent reviews the errors**, finds that the HR system changed a field name, fixes the tool on a copy, reruns the tests, and reports what it changed.

People set the intent, approved one gate and judged the result. Agents did the rest.

### Two Modes of AI Work

A table contrasting assistant mode (personal, ad-hoc, human-checked) with application mode (team process, repeated, mostly autonomous, SOP-driven).

- Assistant: personal productivity vs Application: automate team/company process
- Ad-hoc vs repeated work
- Human checks everything vs mostly autonomous
- Time/cost insensitive vs sensitive
- AI explores and plans vs AI follows standard procedures

### Requirements for "Application Mode" AI

Maps each application-mode outcome to a technology requirement.

- Team process → central implementation and distribution
- Repeated work → testing, access control, versioning
- Mostly autonomous → high AI reliability/consistency
- Time/cost sensitive → balance time, cost and quality
- Follow SOPs → more determinism and auditability

## Choosing what to automate, and with what

### Every decision scales with tokens or with headcount

| | The choice | Scales with tokens | Scales with headcount |
| --- | --- | --- | --- |
| **1. Problems** | Reinvent the process, or add agentic grease? | Reinvent | Grease |
| **2. Process** | A few high-caliber experts, or large teams? | A few experts | Large teams |
| **3. Technology** | A few platforms with maximum reuse, or pick from many? | A few platforms | Many |

A transformation that makes the token-powered choice on all three compounds: each new application is cheaper and faster than the last. One that makes the headcount choice on any of them stalls at the pace of its people.

### Problems: reinvent the process, don't grease it

| Agentic grease | Reinvented |
| --- | --- |
| An agent dropped into a human process | The process redesigned around agents |
| People still route, check and wait | Agents do the work end to end; people steer and approve at the gates |
| The process stays as slow as its slowest human step | The process runs at the speed of its agents |
| "The AI drafts the letter; a person still routes and files it." | The letter is checked, drafted, approved where needed and sent, in minutes |

Start with the high-impact processes: the ones already running in the service desk and the HR system, not "we did AI too" projects.

**A useful test:** if the process diagram after the change looks like the one before, with an AI box added, it is grease.

### Technology: a few platforms, each hosting one kind of asset

| Asset | The decision |
| --- | --- |
| **Data** | Which databases and systems of record? |
| **Knowledge** | Which search and content store? |
| **Business logic / applications** | Which workflow and application platform? |

Agents build, run and manage across all of them. Fewer is better.

Reuse and modularity: build each capability once, and use it in every application. A connection to the HR system, a tool that looks up an employee, or a policy document set up once should serve every application that needs it.

### Three tests for any platform

The three tests are the three pillars of an autonomous system. Each pillar is autonomous only when the one it depends on can be trusted.

| Test | What to demand | How Thunk.AI meets it |
| --- | --- | --- |
| **1. Agents build the applications** (agentic build) | Agents can design, build, test and change every application on it | The Forward Deployed Agent (Claude, Codex) builds and changes thunks through the Builder MCP, and can test each change on a copy first |
| **2. The platform runs them autonomously** (agentic execution) | It runs reliably with no one watching | The runtime keeps each run inside its intent: typed state, strict tool calling, verification, escalation, bounded runs |
| **3. The platform and its applications are managed autonomously** (agentic operation) | Agents can monitor, diagnose and fix | The Forward Deployed Agent troubleshoots errors from the work log, step diagnostics and tool history, through the same Builder MCP |

### Reliable execution is the gating test

You can take a person out of the loop only when you can predict what the agent will do without them.

- An agent that is right 90% of the time needs a person checking 100% of its runs. That is assistance, not autonomy.
- An agent that does what it was designed to do, and stops and asks when it can't, can be left to run.

An agent that builds applications has no value if what it builds can't be trusted to run. An agent that manages them has nothing to stand on if "working correctly" isn't defined.

**What reliability means.** A workflow runs again and again, on similar but different inputs. Its execution matches its intent when it shows:

| Outcome | What it means |
| --- | --- |
| **Correctness** | It achieves the intended outcome on each case |
| **Process conformance** | It follows the intended process on each case |
| **Consistency** | It acts the same way on the same or similar inputs |
| **Scope** | Where inputs go beyond what the intent spells out, it makes a sound decision, including handing the case to a person |

Ask every vendor how they measure each of these, on your cases.

### What to demand of the common runtime

| Area | What to demand | Thunk.AI |
| --- | --- | --- |
| **Where it runs** | In your own cloud tenant if you need it, with your own model keys | Public service, a dedicated private instance, or a private instance in your own GCP, Azure or AWS tenant |
| **Models** | Any frontier model, chosen per task, with no rewrite to switch | One model gateway; model choice at the account, thunk and step level; your own provider credentials |
| **Identity** | Agents never have more access than the people they act for | The AI acts as the thunk owner, or as the end user on their behalf; no privileged mode |
| **Security** | Defenses against the new attacks: prompt injection, instructions hidden in data, hostile code | Input and tool-output checks, instructions only from the application model, sandboxed code, request-forgery protection |
| **Change control** | Every change versioned, reviewable and reversible | Version history with restore, a work log written by people and agents, Workflow Review, environments from prototype to production |
| **Testing** | The intent as executable tests that run on every change | Test work items with rule and AI-graded assertions, replay of side-effecting tools, scheduled test runs |
| **Visibility** | For every run: what the agent saw, did and why | Every model call and tool call recorded with its arguments, result and explanation |
| **Compliance** | Certifications and data controls you can show an auditor | SOC 2 Type II, ISO 27001; no training on your data; retention and deletion controls |

### Questions to ask any vendor

1. Show me an AI agent building a complete application on your platform, from a description, including its tests.
2. Where is the application's intent written down, and can I read it without reading code?
3. What stops a run from doing something the application wasn't designed to do? What happens when it can't finish?
4. How do you measure reliability, on my cases, before I go live? How would I know if it drops after?
5. How would I know, tomorrow morning, which runs went wrong last night and why? Can an agent find out for me?
6. How do my employees' agents (Claude, Copilot) reach the applications? Do I have to build a UI?
7. What does each application carry that the platform should have provided?
8. Can it run in my own cloud tenant, with my model keys? Whose identity does the agent use when it acts?
9. What does a case cost in tokens, and what can I do to lower it without losing reliability?

### Six Challenges Limiting Enterprise AI Adoption

Lists six adoption challenges: reliability, capacity, fragmentation, cost, governance and stability.

- Reliability: demos prove only the happy path
- Capacity: engineer-dependent projects bottleneck central IT
- Fragmentation: MCP sprawl and per-vendor agent layers create an N×N connectivity problem
- Cost: token-hungry frontier models; cost per unit of work is not visible
- Governance: prompt injection is under-defended. Stability: monthly change, vendor lock-in

### The Value of an AI Application Platform

An application platform shifts cross-cutting concerns to a shared layer through an application model, a design environment and guarantees of execution.

- Analogy: databases absorbed transactions and app servers absorbed sessions
- Application model: a structured vocabulary that separates intent from implementation
- Design environment: fast iteration, AI-assisted authoring, testing, traces, lifecycle
- Guarantees of execution: the platform owns reliability, efficiency, auditability, compliance, security and lifecycle

## Who does what, and which decisions people keep

### Who does what

| Who | Their job | What they no longer do |
| --- | --- | --- |
| **Process owners** | Decide what each application should do, approve at the gates, judge the results | Write requirements documents for a development team |
| **A few AI experts** | Steer the Forward Deployed Agent; review its designs and tests; own the platform patterns the enterprise reuses | Hand-build and hand-test each application |
| **The Forward Deployed Agent** | Designs, builds, tests and fixes applications; troubleshoots errors | — |
| **The platform** | Runs every case, enforces the bounds, records everything | — |
| **Platform administrators** | Environments, model credentials, identity, governance settings | Run a separate stack per application |
| **Employees** | Ask their own agent for what they need | Learn each application's screens |

### The gates people keep

People stay in the loop where their judgment matters, not where a process has always waited.

| Gate | What a person decides | How it works on Thunk.AI |
| --- | --- | --- |
| **The intent** | What the application should do and the rules it follows | The application model: the Workflow Plan, typed workflow state, AI Instructions |
| **Ready for production** | Is the design sound, and do the tests pass? | Workflow Review findings and test results; moving the thunk to the Production environment |
| **Approvals in the process** | The cases that need a person: unusual, high-value, high-risk | Approval gates and human steps; the AI can ask a person and wait |
| **Changes in production** | Which agent changes reach live applications | Forward Deployed Agent permissions by lifecycle stage; production thunks are locked against its edits by default |
| **The results** | Is it working, and where should it improve? | Monitor pane, step diagnostics, the work log, test pass rates over time |

**Widen autonomy as evidence builds.** Start with approval gates on, measure against tests and live results, and remove a gate when the evidence says the agent can be trusted at that point.

### Building the team's skills

The scarce resource is no longer engineering capacity. It is the judgment to steer agents. Invest in:

- **Writing intent:** stating outcomes, rules and the cases that need a person, precisely enough to test.
- **Designing for reliability:** dividing work into steps, typing the state, choosing which rules become code.
- **Testing:** turning real cases into tests with known answers, and reading what a failing test says.
- **Working with agents:** directing the Forward Deployed Agent, reviewing its changes, and deciding when to trust them.

## Running a transformation, and managing its risk

### Prove it fully in two transformations, then repeat

Pick two high-impact domains and make them fully token-powered, end to end, before widening:

| Start with two | Then repeat across |
| --- | --- |
| IT service management | Finance, procurement, quality, regulatory |
| HR services | Commercial, supply chain, facilities, legal, security |

Run each with a few of the enterprise's own experts, working closely with the Thunk.AI team. Milestones in weeks, not quarters.

"Fully" matters. A domain that is half reinvented keeps its old costs and adds new ones. A domain that is fully reinvented becomes the pattern every other domain copies.

### The path for each process

1. **Choose.** Pick the process, name the person who steers it, and agree what success looks like.
2. **Redesign.** Start from the outcome, not today's steps. Decide which decisions need a person and which don't.
3. **Write the intent and the tests.** Turn real past cases with known answers into tests before building anything.
4. **Build with the agent.** The Forward Deployed Agent builds the application in a prototype environment and runs the tests until they pass.
5. **Review and promote.** The process owner reviews the design and the test results, then moves it to production.
6. **Run with gates on.** Keep approval gates where the risk is; watch the results.
7. **Publish to employees' agents.** Each application publishes its tools and workflows; employees reach it through their own agent.
8. **Operate with agents.** The Forward Deployed Agent reviews errors on a schedule and proposes or makes fixes, tested on a copy first.
9. **Widen and reuse.** Remove gates the evidence supports. Reuse the connections, tools and documents in the next process.

### Measuring success

Measure each process before and after, on the same cases:

| Measure | What it tells you |
| --- | --- |
| **Reliability on the test suite** | Whether execution matches the intent, before and after every change |
| **Share of cases handed to a person** | How much autonomy the process has earned, and where the agent is still unsure |
| **Cycle time per case** | Whether the process now runs at the speed of its agents |
| **Cost per case** | Tokens plus the people time still spent; the published benchmarks run from a few cents to under half a dollar per case |
| **Time to change** | How long it takes to ship a change to the process, from request to production |
| **Errors found by people downstream** | Whether reliability holds in production, not only in tests |

Report these per process and across the portfolio. The portfolio view shows whether each new application is cheaper and faster to deliver than the last.

### The risks, and how to manage them

| Risk | How to manage it | On Thunk.AI |
| --- | --- | --- |
| **Wrong results in production** | Tests before go-live; gates until the evidence supports removing them; verification on every run | Tests, approval gates, the AI Guardian's checks, escalation to a person |
| **Data leaving the enterprise** | Run in your own tenant, with your own model contracts | Private instance in your tenant; your provider keys; no training on your data |
| **Agents doing too much** | Agents act with no more access than a named person; each step can use only the tools it was given | The AI acts as the thunk owner or the end user; per-step tools; limits on what the Forward Deployed Agent may change |
| **New attacks on agents** | Treat every input and tool result as untrusted | Prompt-injection checks on inputs and tool outputs; instructions only from the application model |
| **Costs that drift** | See spend per environment and per application; choose the model per task | Spend tracked per environment in the model gateway; model choice per step |
| **Lock-in** | Keep the intent in a readable, portable form, and keep model choice open | A declarative application model, readable in full through the Builder API; any frontier model through one gateway |
| **Audit and compliance** | Every change and every action traceable | Versioned definitions, the work log, every model and tool call recorded; SOC 2 Type II, ISO 27001 |

### What not to do

- **Don't start with a showcase.** Start with a process people depend on, where the improvement is visible.
- **Don't add AI to a process you haven't redesigned.** You will pay for both.
- **Don't staff the transformation like a systems-integration project.** A few experts and agents move faster than a large team.
- **Don't build each application its own stack.** Every application built that way carries its own code, testing, monitoring and integrations forever.
- **Don't remove the gates on day one.** Earn autonomy with evidence, one gate at a time.
- **Don't buy a model and call it a platform.** The model is not the system.

## Processes other teams start with

### Thunk.AI in Action: Enterprise Workflows

Table of example workflows across life sciences, banking, financial services, knowledge, commercial, and enterprise operations.

- Life sciences: CMC variations, DSUR/PBRER, CAPA, safety narratives, ICSR intake
- Banking: fraud, AML, SAR drafting, KYC/CDD, credit memos
- Financial services: document extraction, investment research, onboarding
- Knowledge/records, commercial/market access, ServiceNow ITSM, audit response

### The Full Suite

Five scenario categories make up the Financial Services Automation Suite as starting points for customization.

- Client/Customer Lifecycle: KYC/AML onboarding, client servicing & case management
- Compliance, Risk & Controls: transaction monitoring, regulatory change, internal audit
- Financial Operations: trade processing & exception handling, reconciliations
- Credit & Lending: loan origination & underwriting, covenant monitoring
- Investment & Wealth: research & portfolio ops, client reporting & review prep
