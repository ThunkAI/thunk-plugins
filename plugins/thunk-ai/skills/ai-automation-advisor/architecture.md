<!-- GENERATED, DO NOT EDIT: built from the Thunk.AI help articles `thunk-ai-deployment-options`, `connecting-to-external-systems-and-tools`, `access-to-enterprise-data`, `custom-datasets`, `use-modularity-effectively-when-building-a-thunk`, `building-thunks-from-reusable-parts`, `publish-your-thunk-as-an-mcp-server-for-ai-agents`, `safety-and-security-overview`, `run-tools-with-each-end-users-own-credentials`, `token-costs-what-your-thunk-spends-on-ai`, `enterprise-requirements-for-an-ai-agent-workflow-platform`. Edits here are overwritten and never committed; change the article in the source repository instead. -->

> Help articles bundled in this skill's folder: `advise-on-ai-automation` is `SKILL.md`; `examples-of-useful-thunks` is `scenarios.md`.

This file is longer than one read may return. A truncated read keeps the start and the end and
drops the middle. If you see a "truncated" notice, you already have this guide and the end of
the file: use the contents below to fetch only a dropped heading you still need. Each such read:
150 lines max. Do not page the whole file, and do not fetch several ranges in one turn. Slug
tables of help articles are an index — read 1–3 articles per task through the FDA MCP, one
article per call, not the whole table.

Contents (line numbers in this file):
- Where it runs, and who runs it: lines 61-135
  - The concept of cloud "tenants": lines 63-70
  - Thunk.AI deployment options: lines 71-80
  - Choice of AI models: lines 81-92
  - Deployment scalability: lines 93-104
  - Deployment in a private instance: lines 105-135
- How it reaches your systems and data: lines 136-251
  - How to choose a connection type: lines 138-202
  - Narrow a connected tool with a Tool Wrapper: lines 203-208
  - Configuring access from/to an "on-premise" private instance: lines 209-216
  - Configuring access from/to a "public" multi-tenant instance: lines 217-237
  - When to use a database: lines 238-251
- One large thunk or several, and what to share between them: lines 252-393
  - Why build in modules: lines 254-269
  - Use a separate thunk for the module: lines 270-281
  - Shape the interface around the business, not the vendor: lines 282-289
  - Split by capability, and keep writes separate: lines 290-295
  - Example: a CRM behind a plug-in connection: lines 296-306
  - Steps are parts of the process: lines 307-314
  - Tools are what the agent works with: lines 315-323
  - Choose the kind of tool: lines 324-333
  - When to use interchangeable modules: lines 334-347
  - The unit: a tool: lines 348-360
  - Composing tools within a thunk: lines 361-370
  - Sharing tools across thunks: lines 371-374
  - Agreeing on an interface: lines 375-378
  - Offering tools to AI agents outside Thunk.AI: lines 379-384
  - Working as a team: lines 385-393
- How other AI agents use it: lines 394-426
  - Choose what agents see: lines 403-413
  - Share how agents connect: lines 414-426
- Security, and whose access the AI uses: lines 427-529
  - Platform mitigations of common risks: lines 431-444
  - Principle of Least Privilege: Mitigating AI Manipulation Risks: lines 445-454
  - Multi-Layered Input and Output Sanitization: Guarding Against AI Manipulation: lines 455-464
  - Controlled Interaction with All Systems: Preventing Unauthorized AI Actions: lines 465-474
  - Customer-Controlled LLM Integration: Enhancing Data Sovereignty: lines 475-482
  - Commitment to Transparency: Addressing AI-Specific Concerns: lines 483-495
  - Deployment Security: lines 496-505
  - Run tools with each end user's own credentials: lines 506-511
  - Who it applies to: lines 512-517
  - What the end user sees: lines 518-529
- What the AI runs cost: lines 530-558
  - Concepts: lines 532-558
- What to require of any platform: lines 559-638

Thunk.AI's help articles on architecture, grouped by the question a technical leader asks. Read the group you need.

## Where it runs, and who runs it

### The concept of cloud "tenants"

A cloud infrastructure provider (like AWS, Azure, GCP) treats each customer as a tenant (someone who rents a set of server infrastructure). The server infrastructure, data, and network traffic of one tenant are isolated from the infrastructure of another tenant. This isolation is accomplished by a combination of hardware and software automatically provided by the cloud hosting provider. As a customer of cloud hosting services, you have a greater degree of access control over services that are hosted within your tenant.



On the other hand, when you use an external service (eg: you decide to call the Google Maps API), it does not run in your tenant. Such services that are hosted in the cloud serve many customers at the same time. They are called “multi-tenant” services. This may lead to the concern that your API call data might be commingled with data from other customers. This is a common concern with public SaaS services. However, a well-implemented multi-tenant service will ensure in its implementation that traffic from different customers stays isolated from each other, and it will provide contractual guarantees of isolation. As a customer of a multi-tenant service, you rely on these contractual guarantees to maintain isolation of your data.

### Thunk.AI deployment options

There are three types of deployments available:

1. _Public multi-tenant cloud service run by the Thunk.AI team _ - this is the shared multi-tenant cloud-hosted SaaS version of Thunk.AI. This is the ideal option for small and medium-sized businesses. It is straightforward to use with no initial infrastructure provisioning. This public instance of the Thunk.AI SaaS service (accessible at [https://app.thunk.ai](https://app.thunk.ai/)) is currently hosted in a tenant owned by the Thunk.AI team on the Google Cloud Platform (GCP) public cloud.
   
2. _Private-instance single-tenant cloud service run by the Thunk.AI team_ - this is a single-tenant cloud-hosted SaaS version of Thunk.AI. Each customer gets their own unique instance, which is still in the cloud but in a unique tenant managed by the Thunk.AI team. This approach does involve initial provisioning and has higher ongoing maintenance costs. This is the ideal option for medium-sized and enterprise businesses that are comfortable with the trade-offs of utilizing cloud-hosted SaaS services, but want the benefits of service tenant isolation. The Thunk.AI private instance can connect to data and resources in the customer's tenant using private networking services (eg: Private Link capabilities offered by the cloud service provider).
   
3. _Private-instance "on-tenant" service run by the customer - _this is a private instance of the Thunk.AI service installed and hosted within a cloud tenant owned by the customer. This cloud tenant could be hosted on AWS, Azure, GCP, or an on-premise data center that supports modern Kubernetes-based deployments. All services are managed by the customer's IT team potentially with collaboration from the Thunk.AI team. This is the option suitable for customers who want absolutely no data to leave their network boundaries, but it has the highest costs of provisioning and maintenance. This is particularly beneficial for industries with stringent data privacy and security regulations (help article `safety-and-security-overview`).

### Choice of AI models

In all three types of deployments, the AI LLM models used can be any of the well-known public models hosted by large AI providers (GPT hosted by OpenAI or Azure, Claude hosted by Anthropic or AWS, Gemini hosted by Google).



Customers using the on-premise private instance can choose to utilize an AI model hosted within their cloud tenant (for example, a customer deploying within an AWS tenant could choose to use the Claude models hosted in AWS Bedrock).



If utilizing a cloud-hosted LLM (like OpenAI's GPT), we recommend that enterprise customers can set up their independent contracts with the LLM providers and register their LLM API keys with the Thunk.AI platform for use. For small and medium-sized businesses using the public multi-tenant version of the Thunk.AI service, a simpler option is to utilize the default contract that Thunk.AI has with these LLM providers. In effect, your workload would utilize LLMs via our contract with the LLM provider and using our LLM API keys.

### Deployment scalability

The Thunk.AI service is designed for elastic and dynamic scale. In other words, the service can deploy new server instances to handle larger workloads, and reclaim them when the workload no longer requires it.



The ability to deploy at scale ensures that Thunk.AI can accommodate the needs of large enterprises. This scalability is crucial for organizations that anticipate growth or have fluctuating workloads, as it allows them to adjust resources dynamically without compromising performance or efficiency.



This article describes the technical limits (or lack thereof) to the scalability of the service. However, depending on your specific subscription level and as described in your subscription contract, throttles may be imposed on scalability and throughput.

### Deployment in a private instance

The single-tenant private instance of the Thunk.AI service differs from the public multi-tenant version in just a few ways. Here, we describe one specific case where the private instance is installed in the customer's existing AWS tenant. Similar descriptions apply to customer tenants in the other cloud providers or in a custom on-premise data center.

1. Instead of being hosted on GCP, it is hosted on AWS in a standalone AWS tenant provided by the customer.
2. All Google Cloud services are replaced with equivalent AWS services as described below
   1. GKE (Google Kubernetes Engine) -> EKS (Elastic Kubernetes Service)
   2. Artifact Registry -> ECR (Elastic Container Registry)
   3. Google Cloud Storage -> Amazon S3 (Simple Storage Service)
   4. RabbitMQ -> Amazon MQ (RabbitMQ compatible)
   5. PostgreSQL Compatible DB -> Amazon RDS (PostgreSQL)
   6. Redis Compatible KV Store -> Amazon ElastiCache (Redis)
   7. Load Balancer -> Elastic Load Balancing (ELB)
3. The OpenAI LLMs are replaced by the Claude Sonnet LLM hosted on AWS Bedrock
4. The perimeter services originally hosted in CloudFlare are moved to AWS-equivalents.
5. Third-party monitoring services are removed or replaced by AWS-internal monitoring services.
6. The end-user authentication models allowed by the service are configured to whatever is allowed and appropriate in the customer's environment.








Other than these changes, the AWS private instance version of the Thunk.AI platform is essentially identical to the public multi-tenant version. While the public version is redeployed with the latest updates daily, the private instance may deploy the latest updates less frequently.

##

Source: [Thunk.AI Deployment Options](https://info.thunk.ai/en/articles/10706999-thunk-ai-deployment-options)

## How it reaches your systems and data

### How to choose a connection type

Follow this guide, which starts with the simplest and easiest way.



#### Use an official MCP server.

Many services provide an MCP server that you can connect to out of the box. This is usually a URL that you can copy from the service.




#### Use a REST API with an OpenAPI spec.

If you don’t have an MCP server, you can use a REST API that has an OpenAPI spec. On the connection, set the **API Base URL** and an **OpenAPI Spec URL**. Thunk.AI converts the spec’s operations into tools for that connection. It also adds the six generic HTTP tools below, so you can still call a path that is not in the spec.






#### Use a REST API without an OpenAPI spec.

If you don’t have an OpenAPI spec, you can still call the API. On the connection, set the **API Base URL** and the authentication method. Thunk.AI adds these six tools:

| Tool | What it does | On by default? |
| --- | --- | --- |
| `generic_api_get` | HTTP GET | Yes |
| `generic_api_post` | HTTP POST with a JSON body | Yes |
| `generic_api_put` | HTTP PUT with a JSON body | No — turn it on |
| `generic_api_patch` | HTTP PATCH with a JSON body | No — turn it on |
| `generic_api_delete` | HTTP DELETE | No — turn it on |
| `generic_api_post_binary` | HTTP POST of a file’s raw bytes | No — turn it on |

Each tool takes a relative **path** that starts with `/` and is appended to the **API Base URL**. GET and DELETE can also take query parameters. POST, PUT, and PATCH take an optional JSON body.

A full URL for a different host is refused, so the connection's credentials only go to its own host. To call another host, add another REST API connection for it. For a public API that needs no sign-in, choose **No Authentication**. A code tool that reads several hosts calls each connection by name, as shown in How custom code tools work (help article `how-custom-code-tools-work`).

When the API answers with any status other than a 2xx success, the call fails, and the AI agent sees the status, the address called and the API's response. The same goes for a call that cannot reach the API or is refused. The step can stop when the same tool keeps failing, so a step that expects some calls to fail (for example a lookup that can return 404) should say in its directions what to do then. In a code tool, a failed call throws; see How custom code tools work (help article `how-custom-code-tools-work`) to read the status and response instead.

To use a tool that is off by default, open the thunk’s **Connections** pane, select the library for that connection, enable the library if it is not already on, and turn the tool on.




#### Upload a file through a REST API connection

Use `generic_api_post_binary` when the API wants the file itself — raw bytes — not a JSON object. Attachment and file-upload endpoints often work this way.

The tool does not take the file bytes as an argument. It takes:

- **path** — the upload path on the API, starting with `/`. You can put query parameters in the path (for example `/files/upload?name=report.pdf`).
- **mimeType** — sent as the request’s Content-Type (for example `application/pdf` or `image/png`). Leave it empty to send `application/octet-stream`.
- **publicContentUrl** — an http(s) URL the file can be downloaded from without signing in to the API. Use a public URL, or a signed download URL (help article `pass-a-file-to-a-connected-tool-with-a-signed-download-url`) for a file on this thunk.

Thunk.AI downloads that URL, then POSTs the downloaded bytes to your API with the connection’s authentication. The download itself does not use the API’s credentials.

1. Add a **REST API** connection with the **API Base URL** and authentication.
2. In the thunk, open **Connections** and enable the library.
3. Turn on `generic_api_post_binary`.
4. Give the AI agent a downloadable URL, the MIME type, and the upload path. For a file on this thunk, turn on **Convert URLs to signed download URLs** for `publicContentUrl`, or in a custom code tool (help article `how-custom-code-tools-work`) pass `getDownloadLink()`.

Do not use `generic_api_post` for these endpoints — that tool sends a JSON body, not the file.

### Narrow a connected tool with a Tool Wrapper

Connected tools are often general — a search with many filters, or a ticket tool with many fields. If a workflow always calls one the same way, open the tool's detail and choose **Customize this tool** to build a **Tool Wrapper** that fixes the arguments you always use and leaves the AI agent only the inputs that change. See How to build a Tool Wrapper (help article `how-to-build-a-tool-wrapper`).

Source: [Connecting to External Systems and Tools](https://info.thunk.ai/en/articles/14832399-connecting-to-external-systems-and-tools)

### Configuring access from/to an "on-premise" private instance

If the customer's deployed Thunk.AI instance is a private deployment in your corporate cloud tenant, then the Thunk.AI platform service has default network access to your internal corporate applications and databases. However, access to cloud file systems and external applications needs to be configured.

1. Network access needs to be allowed/provisioned to allow access to the cloud file system (Microsoft SharePoint or Google Drive) used by the customer.
2. Network access needs to be allowed/provisioned to allow access to the public internet services needed for the AI workflow (eg: Google Search APIs, or access to the customer's Salesforce CRM instance).
3. For incoming requests, appropriate ingress ports need to be opened, provisioned, and secured to support incoming webhooks and REST API calls. Incoming email may need to be configured separately in the customer's firewall service (eg: Cloudflare)

### Configuring access from/to a "public" multi-tenant instance

On the other hand, if the customer utilizes one of the other deployment options (for example, the public instance of Thunk.AI at [https://app.thunk.ai](https://app.thunk.ai/)), the access to services on the public internet are straightforward as is the handling of incoming requests.



However, for AI agents to be able to access enterprise applications and databases that are protected behind a corporate firewall, appropriate network access needs to be opened/provisioned. While there are complex and custom mechanisms implemented in some environments to enable this (various kinds of "proxy" servers), the most common mechanism is to **whitelist the IP addresses **of the multi-tenant Thunk.AI agent host services. That whitelist is provided below as of February 2025. Please note that this list might occasionally change as we scale our service or modify our infrastructure:



35.239.191.23  
34.16.85.96  
34.136.161.249  
34.67.244.155  
34.44.127.89  
34.66.228.101  
34.60.199.231  
34.30.40.194

Source: [Access to Enterprise Data](https://info.thunk.ai/en/articles/10517902-access-to-enterprise-data)

### When to use a database

| You need | Use |
| --- | --- |
| Units of work that move through the Workflow Plan | Work items |
| Documents the agent searches by meaning | Content folders (help article `content-folders`) |
| A table of values the workflow looks up or updates exactly | A table in one of the thunk's databases |
| Reference data that people keep in a spreadsheet | A table imported from it (see **Start from a spreadsheet**). When the spreadsheet must stay the system of record, a Spreadsheet Lookup tool (help article `how-to-build-a-spreadsheet-lookup-tool`) that reads it in place |
| A record that already lives in another system | A connection (help article `connecting-to-external-systems-and-tools`) to that system |

Before writing a lookup table into a custom code tool, or into AI instructions, put it in a table. The values stay editable without changing code, and every step uses the same copy.

Source: [Databases](https://info.thunk.ai/en/articles/18537404-databases)

## One large thunk or several, and what to share between them

### Why build in modules

**Smaller units are easier to understand.** A step that does one thing, or a tool with a name, inputs and an output, can be read and reasoned about on its own. Someone new to the thunk can follow the workflow one module at a time.

**One module can change without touching the rest.** When the parts of a thunk depend on each other only through their boundaries (a step's inputs and outputs, a tool's name and arguments), you can rewrite or replace one part and leave the rest alone. Moving from a test system to the real one, or from one vendor to another, becomes a change in one place.

**Modules make the thunk more reliable.** Each module can be tested by itself, so a failure points at one part instead of the whole workflow. AI agents are also more reliable when the work they are given is smaller and the content they read is limited to what the task needs. A step that does one job with a few tools makes fewer mistakes than a step that does five jobs with thirty.

The rest of this article covers three places where modularity pays off:

1. Putting each external system behind a module.
2. Dividing the work inside a thunk into steps and scoped tools.
3. Using interchangeable modules when the same workflow serves many kinds of work items.

---

### Use a separate thunk for the module

Build the module as its own **MCP server** thunk: a thunk that has tools but no workflow. The workflow thunk reaches it through a **plug-in connection**, which names the tools the workflow needs without naming who provides them. See Reuse thunk interfaces and plug-in connections (help article `reuse-thunk-interfaces-and-plug-in-connections`).

Keeping the module in a separate thunk means:

- It can be built, tested and changed by a different person than the workflow.
- Several workflow thunks can share it.
- A **mock** of the system, with test records you control, can stand in for the real system while you build and test. Switching to the real system is a change to the plug-in connection's binding, not to the workflow.

Tools inside the workflow thunk itself are fine for a prototype, or for a system that only one thunk will ever use. Move them into their own thunk when a second thunk needs them, or when you want to test against a mock.

### Shape the interface around the business, not the vendor

Name the tools for what the workflow needs to do (`find_customer`, `get_open_cases`, `issue_refund`), with inputs and outputs in the workflow's terms. Don't copy the vendor's API endpoints one for one.

A business-level interface keeps the workflow independent of the system behind it. When the real system's API looks different, implement the interface with a thin **adapter**: an MCP server thunk whose tools call the real system and translate its answers into the interface's shape. The workflow doesn't change. Give the adapter a connection to the system (its MCP server, or a REST API connection), and make each interface tool a short code tool that calls that connection's tool and returns the interface's output. The credentials and the HTTP calls stay on the connection, so each adapter tool is only the translation. If only the tool names differ, rename the tools on the connection instead of building an adapter (Reuse thunk interfaces and plug-in connections (help article `reuse-thunk-interfaces-and-plug-in-connections`)).

Base the fields, ids and error answers on what the real system returns (an unknown id, a refund larger than the charge), so that the mock behaves like the real system and the adapter stays thin.

### Split by capability, and keep writes separate

Make each module about one business capability ("customer lookup", "case updates") rather than one module for everything a large system can do. Keep the tools that change records apart from the tools that only read them. Then each step can be given only the tools it needs, and a step that should only look things up can't change anything.

A write that must follow a rule, such as a refund whose amount is computed from a policy, belongs in a **Custom Code Tool** that checks the rule before it calls the write tool, not in step directions the agent might misread.

### Example: a CRM behind a plug-in connection

The CRM example in Reuse thunk interfaces and plug-in connections (help article `reuse-thunk-interfaces-and-plug-in-connections`) shows the whole pattern:

1. Define an interface for the CRM tools the workflow needs, such as `find_account` and `get_account`, each with inputs and an output.
2. Build an MCP server thunk from the interface. Its tools start with the right names and inputs, and you write their implementations, against made-up records in a database table or against the real CRM. See "Replace the live tools with stand-ins" in Improve a live thunk safely (help article `improve-a-live-thunk-safely`).
3. On the workflow thunk, add a plug-in connection named `CRM` that requires the interface, and bind it to that server. The workflow's agent calls `find_account_crm` and `get_account_crm`.
4. Later, bind `CRM` to a different implementation (the production CRM, or an adapter in front of a third-party server). The steps and their directions stay the same.

---

### Steps are parts of the process

A **step** is a meaningful part of the business workflow: something a person who knows the process would recognize, such as "check the claim against policy" or "draft the reply". Each step has its own directions, its own inputs and outputs on the work item, and it can have its own review gate. The Workflow Plan (help article `workflow-plan`) is the list of these steps, and it should read like the standard operating procedure it automates.

A step is also limited by practical constraints. By default, each run of a step's AI agent gets about five minutes of active working time, counting the AI model's work and the tool calls it makes. When it runs out, the agent is asked to wrap up its work. A step whose work regularly takes longer, or that reads more content than fits comfortably in one task, should be split into smaller steps, each still a meaningful part of the process. Splitting along the lines of the process (gather the facts, decide, act) usually works better than splitting at arbitrary points.

Keep steps coarse. A step can carry several actions in order — do A, then B with what A produced, then C — and the agent follows them when the directions number them plainly (see "Number the process" in How to write effective AI instructions (help article `how-to-write-effective-directions`)). Don't add a step only to force an order: each step boundary adds a hand-over, another run and more time. Put a boundary where the process has a real stage, such as where a person would review the work or where the work changes hands.

### Tools are what the agent works with

A **tool** is something the agent is given so it can do its work: look something up, compute a value, send a message. A tool by itself is not part of the process. The same tool can be used by several steps, and a step's directions say what to do, not how each tool works inside.

Scope the tools in two ways:

- **Give each step only the tools it needs.** Turn off the tools and connections a step doesn't use, and use conditional tool availability (help article `conditional-tool-availability`) when a tool should be offered only for some work items. A smaller set of tools means fewer wrong choices.
- **Package a piece of work as a tool so the agent's context stays small.** When a step needs a multi-part task that has its own instructions and reference material, such as researching a supplier or checking a document against a checklist, build it as a **Custom AI Tool**. The tool runs its own AI agent with its own instructions and tools, and the step's agent sees only the result.

### Choose the kind of tool

| Use | When |
| --- | --- |
| **Custom AI Tool** | The work needs judgment, has its own instructions, or reads a lot of content the step's agent doesn't need to see. |
| **Custom Code Tool** | The work follows fixed rules: a calculation, a validation, a write that must obey a policy, or calls to other tools in a set order. Code gives the same answer every time and uses no AI unless it calls an AI tool. It reads reference data from a database table rather than holding its own copy, and leaves judgment about free text to the agent. |
| **Tool Wrapper** | An existing tool, often a connection's tool, is too general. A wrapper fixes some of its arguments and gives it a name and inputs for one job. |

See Custom Tools (help article `custom-tools`), How custom code tools work (help article `how-custom-code-tools-work`) and How to build a Tool Wrapper (help article `how-to-build-a-tool-wrapper`).

### When to use interchangeable modules

This is the advanced route, for applications that need to scale: many variants, variants added over time, or variants owned by different teams. Each variant is built and tested on its own, and a new variant is a new module and a new binding case, with no change to the workflow.

For more local control of behavior, simpler mechanisms are usually enough:

- A tool argument, when a tool behaves slightly differently for a few kinds of work items.
- Conditional tool availability (help article `conditional-tool-availability`), when some work items should get an extra tool.
- A step run condition, when a step applies only to some work items. See Control when a step runs and proceeds (help article `run-a-step-only-when-a-condition-matches`).

---

Source: [How to use modularity effectively when building a thunk](https://info.thunk.ai/en/articles/17656195-how-to-use-modularity-effectively-when-building-a-thunk)

### The unit: a tool

A custom-built tool is the smallest part you can build and trust on its own. Each one has its own page in the thunk's **Custom-built tools** pane, with everything you need to work on it in isolation:

- **Definition** and **Implementation** — what the tool is for, its inputs and outputs, and how it does the work.
- **Try It** — run the tool by hand with test inputs.
- **Tests** — saved test cases that check the tool still behaves after every change. See Automated tests for custom tools (help article `testing-custom-tools`).
- **Call history** — every real call to the tool, and for AI tools what each call cost and how long it took. See Tool call history and performance (help article `tool-call-history-and-performance`).

Because a tool has a fixed name, inputs, and outputs, the steps that use it don't need to know how it works. You can improve a tool's implementation without touching the workflow, and your tests tell you whether the improvement broke anything.

For the kinds of tools you can build and how to choose between them, see AI Tools (help article `ai-tools`) and Custom Tools (help article `custom-tools`).

### Composing tools within a thunk

Tools can be built out of other tools:

- A **Custom AI Tool** runs its own AI agent, with its own instructions and its own set of tools. It is the way to package a multi-step piece of AI work — "research this supplier and summarize the risks" — as a single tool that several steps reuse.
- A **Custom Code Tool** can call other tools from its code, in a fixed order, with no AI judgment in between. See How custom code tools work (help article `how-custom-code-tools-work`).
- A **Tool Wrapper** narrows an existing tool to one job by fixing some of its arguments. See How to build a Tool Wrapper (help article `how-to-build-a-tool-wrapper`).

A tool is never able to call itself, so composing tools can't loop back into the same tool. Different tools can still call each other — for example a prepare-message tool that calls a translate tool that itself calls a send tool. The 20th nested tool in a chain fails that step with **Max nested tool depth reached**. If you need a longer chain, put later tools on later workflow steps instead of nesting them.

### Sharing tools across thunks

An MCP server thunk can **export** a chosen set of its tools as a library. A Workflow or Chat thunk exports its workflow, as tools that submit and search requests. Other thunks **import** that library and enable it in their **Connections** pane, and their AI agents call the tools as if they were built in. The importing thunk doesn't need to know how the tools work, or have access to the data behind them — the exporting thunk's owner decides what to share. This is how a central team can publish approved tools for many workflow designers. See Modular reuse of tools (help article `modular-reuse-of-tools`).

### Agreeing on an interface

When several thunks need the same kind of capability but from different systems — "look up a customer", whichever CRM holds them — describe it once as an **interface**. A thunk can declare that it needs an interface, and whoever uses the thunk plugs in a **plug-in connection** that implements it. A tool built to match an interface keeps the interface's name, description, and inputs fixed, so every implementation is interchangeable. See Reuse thunk interfaces and plug-in connections (help article `reuse-thunk-interfaces-and-plug-in-connections`).

### Offering tools to AI agents outside Thunk.AI

External AI assistants and agents connect to a thunk's **MCP server**: to call the tools an MCP server thunk publishes, or to start and follow work items on a Workflow or Chat thunk. See Publish your thunk as an MCP server for AI agents (help article `publish-your-thunk-as-an-mcp-server-for-ai-agents`) and Promote _meta arguments on MCP tools (help article `promote-meta-arguments-on-mcp-tools`).

---

### Working as a team

- **Split the work by part.** One person owns a tool or library and its tests; others build the workflows that use it. A tool's tests are its contract with everyone who depends on it.
- **Share through libraries, not copies.** Copying a tool into another thunk makes two tools to maintain. Exporting it once and importing it everywhere keeps one version.
- **Control who can change what.** Thunk owners and admins edit a thunk and its tools; human agents and end users use it. See Users and Access Controls (help article `users-and-access-controls`).
- **Keep an eye on shared tools in production.** A shared tool's call history shows how every caller is using it, and its cost and time views show whether a change made it slower or more expensive.

Source: [Building thunks from reusable parts](https://info.thunk.ai/en/articles/17176526-building-thunks-from-reusable-parts)

## How other AI agents use it

Every thunk has one **MCP server** that an external AI agent — such as Claude, or an assistant you build yourself — can connect to. What the agent can do there depends on the thunk:

- On a **Workflow** or **Chat** thunk, it can start work items, converse on them and read their results. This works without any setup.
- On an **MCP server** thunk, it can call the tools you publish.

Use this when the caller is an AI assistant. If you instead need to submit structured workflow requests from traditional software or code, use inbound requests via a REST API (help article `inbound-requests-via-a-rest-api`). If the caller should keep the same MCP endpoint when you later swap thunks, put a router (help article `keep-a-stable-inbound-address-with-a-router`) in front. To probe a model this thunk already uses while debugging, without exposing tools, see Debug with a thunk's OpenAI-compatible chat API (help article `use-a-thunks-openai-compatible-chat-api`). For the broader concept of sharing and reusing a thunk's tools, see modular reuse of tools (help article `modular-reuse-of-tools`). To have an AI agent build or troubleshoot thunks for you instead, see Build thunks from Claude Code or Codex (help article `build-thunks-from-claude-code-or-codex`).

### Choose what agents see

On the **Export Interface** tab you control everything an external agent sees when it connects:

- **Name** and **Description** — how your thunk presents itself to the connecting agent. Write these for the agent's benefit, so it can tell when your thunk is the right tool to call. They are the thunk's own name and its **About this thunk** text, so changing either one here also changes it in **Thunk Properties**, and the reverse. Other thunks see the same name when they list thunks to connect to.
- **Tools** — the checklist of this thunk's tools to publish. Only the tools you check are available to external agents; leave the rest unchecked. Pick the smallest set that lets the caller do its job. The tools of a database (help article `custom-datasets`) table start unchecked: publish a custom tool that does the job over the table rather than the table's own tools (see Database patterns: mock systems and shared stores (help article `dataset-patterns-mocks-and-shared-stores`)). On an MCP server thunk, the **Custom-built tools** page lists the tools you checked under **Exported tools** and the rest under **Internal tools**. A tool's **Enabled** switch on that page is a different setting: it controls whether the thunk itself can use the tool, not whether it is published.

Each published tool also tells the connecting agent how it behaves: whether it only reads, whether it can overwrite or delete data, whether it is safe to repeat, and whether it reaches outside systems or people. Agents such as ChatGPT and Claude use these hints to decide which tools they can call without asking first. Built-in tools set their own hints. For a custom tool, set them under **Behavior hints for AI agents** in the tool's settings — see custom tools (help article `custom-tools`).

The same tab offers a downloadable **interface file** that describes exactly this surface — the published name, description, and tools. Share it with whoever is building the calling agent so they know what your thunk offers. Another thunk can require that file as a plug-in connection, or create an MCP server that implements it — see Reuse thunk interfaces and plug-in connections (help article `reuse-thunk-interfaces-and-plug-in-connections`).

### Share how agents connect

The **Access** tab has what an external agent needs to reach your thunk:

- **MCP Server URL** — the address the agent connects to. Copy it and give it to whoever is setting up the calling agent.
- **Authentication** — external agents authenticate with OAuth 2.1, or with an API key sent in the `X-Api-Key` HTTP header.

Create and manage API keys on this tab. Each key is shown only once when you create it, so copy it to a safe place right away; you can return here later to revoke a key. You can leave a key with no expiration, or set it to stop working after 1 day, 1 week, 30 days, 90 days, 1 year, or on a date you choose. These are the same keys used by the thunk's inbound API channel — if you create a key in one place and don't see it in the other, refresh the page.

Only share the URL and an API key with callers you trust, since together they let an agent call your published tools.

Source: [Publish your thunk as an MCP server for AI agents](https://info.thunk.ai/en/articles/16922953-publish-your-thunk-as-an-mcp-server-for-ai-agents)

## Security, and whose access the AI uses

We recognize that integrating AI agents into your workflows introduces unique security challenges beyond those of traditional software systems. We have taken extra security measures specifically designed to address these AI-specific concerns, ensuring the safety and integrity of your data while harnessing the full potential of AI automation.

### Platform mitigations of common risks

1. **Implement Transitive Authentication**: The identity of the thunk owner is transitively used for any tools calls that invoke APIs.
   
2. **Implement Least Privilege Access**: The thunk owner/admins can limit the AI tools available to every agent task. By doing so, they control the surface area of available access to external data and resources.
   
3. **Regularly Audit and Review Access Privileges**: Thunk owners should conduct these reviews as part of the recommended development and lifecycle management process.
   
4. **Platform Monitoring and Logging**: The Thunk platform uses Open Telemetry collectors and cloud specific telemetry and monitoring platforms to record, report, and alert on authentication and authorization events. All tool calls are logged along with their parameters and their results.



Here’s a detailed look at how we’re tackling some distinct challenges posed by AI integration.

### Principle of Least Privilege: Mitigating AI Manipulation Risks

A key concern with AI agents is the potential for them to be misled or manipulated into performing unintended actions, similar to how a human might be manipulated. Our robust back-end architecture is specifically designed to address this risk:

- **Strict Credential Binding**: Our back-end architecture prohibits running agent code with broad, unchecked access. Instead, all AI agents run with the exact same credentials as the human user who creates them. This human user is always the owner of the thunk that defines the AI automation. This means each AI agent can only access data and perform actions that its human counterpart is authorized to do.
- **Inherent Jailbreak Protection**: This architecture inherently mitigates potential “jailbreak” attempts – a unique risk in AI systems where malicious actors try to coerce the AI into performing unauthorized actions. Even if an AI agent is somehow manipulated into attempting an unauthorized action, it will fail due to lack of necessary permissions.
- **No Privileged Mode**: There is no way for an AI agent to enter a more privileged mode or escalate its permissions beyond those of the invoking user. This strict limitation is hardcoded into our system architecture.

By implementing these principles, we create a robust security barrier that prevents scenarios where a compromised or manipulated AI agent could access or modify sensitive information beyond its intended scope. This addresses a key vulnerability specific to AI-driven systems while ensuring that AI agents remain powerful tools within their authorized domains.

### Multi-Layered Input and Output Sanitization: Guarding Against AI Manipulation

AI agents, especially those based on large language models, can be susceptible to prompt injection attacks or may generate unexpected outputs. Our multi-layered approach addresses these AI-specific vulnerabilities:

1. **Input Sanitization**: All inputs to the AI agents undergo thorough checking and sanitization. This process guards against prompt injection attacks – a unique threat in AI systems where carefully crafted inputs could manipulate the AI into performing unintended actions.
2. **Tool Call Validation**: When AI agents make calls to tools or external services, these calls are meticulously monitored and validated. This step is crucial in preventing scenarios where a compromised or malfunctioning AI agent could attempt to misuse tools or access unauthorized services.
3. **Output Verification**: We offer options to configure AI logic as a “judge” to evaluate the sanity and appropriateness of outputs generated by tool calls and by the primary AI agent. This additional layer of AI-driven scrutiny is essential in catching subtle anomalies or potentially harmful content that traditional rule-based systems might miss. It’s particularly effective against AI hallucinations or instances where the AI might generate plausible but incorrect or harmful information.

This comprehensive approach ensures that both the inputs to and outputs from AI agents are secure, mitigating risks specific to AI-driven systems such as data poisoning, output manipulation, or the generation of misleading information.

### Controlled Interaction with All Systems: Preventing Unauthorized AI Actions

AI agents, especially those designed for automation, have the potential to interact with various systems, which could lead to unintended consequences if not properly controlled. Our solution to this unique challenge is a rigorous “tool-only” approach that extends to all interactions, both within and outside the Thunk system:

- **Strict Tool-Based Interaction**: AI agents cannot directly change anything within the Thunk system or affect the external world. All actions, whether internal to Thunk or external, must go through an AI Guardian layer that vets and gates all invocations of and results from invoked tools.
- **Comprehensive Validation**: Each tool interaction undergoes thorough validation to ensure it aligns with expected behaviors and authorized actions. This validation applies to all operations, regardless of whether they affect Thunk’s internal state or external systems.
- **Complete Action Traceability**: Every tool use is meticulously logged, creating a comprehensive audit trail of all AI agent activities. This ensures that every action taken by an AI agent is traceable and accountable.

This architecture acts as a critical safeguard against one of the most significant risks in AI automation: the potential for an AI system to take actions that are technically possible but organizationally undesirable or potentially harmful. By requiring all actions to pass through the AI Guardian layer, we create multiple layers of protection against unauthorized or unexpected AI behaviors, both within our system and in interactions with external environments.

### Customer-Controlled LLM Integration: Enhancing Data Sovereignty

We understand that data control and compliance are paramount concerns when integrating AI into your workflows. To address this, we offer options that put you in control of your data’s journey:

- **Option to Use Your Own LLM Provider API Keys**: Customers have the flexibility to provide their own Language Model (LLM) provider API keys. This option ensures that you have visibility and control over all data shared with the LLM provider.
- **Leverage Existing Agreements**: If you have pre-existing agreements with LLM providers, using your own API key allows you to extend the same contractual safeguards and compliance measures to the data processed through our platform.
- **Enhanced Data Sovereignty**: This approach significantly enhances your data sovereignty, allowing you to adhere to specific data handling requirements, regional regulations, or industry-specific compliance standards.

### Commitment to Transparency: Addressing AI-Specific Concerns

The rapidly evolving nature of AI technology and its associated risks necessitates a strong commitment to transparency:

- We provide regular updates on our security measures and any enhancements we implement, keeping you informed about how we’re addressing emerging AI-specific security challenges.
- We maintain open channels for customers to raise concerns or ask questions about our AI security approach. This is particularly important in the AI space, where new types of vulnerabilities or attack vectors may emerge rapidly.

By fostering this open dialogue, we ensure that our customers are always aware of how their data is being protected in the context of AI-driven automation, addressing the unique trust challenges posed by AI systems.



For more information about our AI-specific security practices or to discuss your particular security needs in the context of AI automation, please don’t hesitate to contact our security team at [security@thunkai.com](mailto:security@thunkai.com).

### Deployment Security

Deploying Thunk.AI to private cloud locations allows organizations to maintain control over their data and infrastructure, which is particularly beneficial for industries with stringent data privacy and security regulations. By leveraging any cloud provider, Thunk.AI can be seamlessly integrated into existing cloud environments, providing a consistent and unified platform for AI-driven automation. See our deployment options (help article `thunk-ai-deployment-options`) for more information.



End-to-end security and encryption are integral to Thunk.AI's deployment strategy, safeguarding data both in transit and at rest. This comprehensive approach to security ensures that data integrity and confidentiality are maintained, meeting the highest standards of data protection.

Source: [Safety and Security Overview](https://info.thunk.ai/en/articles/9650245-safety-and-security-overview)

### Run tools with each end user's own credentials

By default a thunk's tools act as you, the thunk owner (see User identity during agent execution (help article `user-identity-during-agent-execution`)). Some connections should act as the person the thunk is working for instead. An HR chat app should read *that employee's* records, and a mailbox assistant should send mail *as the person asking*. For these, turn on **Use each end user's own credentials**. Each end user then signs in with their own account once, and the connection's tools act as them, with only the access their own account has.

This works for **MCP** and **REST API** connections that sign in with OAuth. It is not offered for Google Drive or Microsoft 365 connections (see **Google Drive and Microsoft 365**).

### Who it applies to

The setting applies to everyone the thunk works for other than you: people with the **End User** role, whether they use the hosted Chat UI (help article `set-up-the-hosted-chat-ui-for-your-thunk`), through the conversational REST API (help article `conversational-interface-via-a-rest-api`), or the thunk's tools from an AI assistant over MCP, and admins and participants who chat with the thunk in the hosted Chat UI.

When there is no end user, for example when you, an admin or a participant run a work item, or when you chat with your own thunk, the tools use your credentials as usual.

### What the end user sees

An end user authorizes each thunk separately.

- **Hosted Chat UI.** When they send a message, a **Connect your accounts** dialog lists each connection that needs their sign-in, with an **Authorize** button. They authorize each one, come back, and send again. If a plug-in connection picks a connection or thunk partway through the conversation, they are asked to sign in as soon as a step picks it, with the same **Authorize** buttons, and the plug-in's tools wait until they have. They are asked once: later steps that need the same sign-in do not ask again.
- **AI assistant over MCP.** The tool does not run. Its result lists each service with a link. The person opens each link in a browser, signs in to Thunk.AI as themselves, approves access, and calls the tool again.
- **Conversational REST API.** The message is refused with status `403`. The body has `reason` set to `end_user_oauth_required` and a `connections` list, each entry with a `displayName` and an `authorizeUrl` to send the person to.

End users can review and revoke what they have authorized under **Authorized Thunks** in their account. An authorization granted through a chat app shows the app it was granted through. See Manage OAuth credentials and authorized thunks (help article `manage-oauth-credentials-and-authorized-thunks`).

Source: [Run tools with each end user's own credentials](https://info.thunk.ai/en/articles/18704245-run-tools-with-each-end-user-s-own-credentials)

## What the AI runs cost

### Concepts

#### What you pay for

Every time an AI agent decides what to do next, it makes a call to an AI model, and each call is billed by the **tokens** it uses — roughly a short piece of a word each. A call's tokens come in three kinds, priced differently:

- **Input** — what the model reads: the step's instructions, the work item's data, the platform's own guidance on how to work, the descriptions of the tools it can use, and everything that has happened in the run so far.
- **Cached input** — input the model's provider recognizes from an earlier call and charges much less for.
- **Output** — what the model writes. Output tokens are the most expensive kind.

Each model has its own prices, and smaller models cost much less than larger ones. For the arithmetic and worked examples, see Understanding LLM costs and latency (help article `understanding-llm-costs-and-latency`).

#### Where the money goes

A run is many model calls, not one. Each call re-reads the run's context — the instructions, the data, and every earlier turn and tool result — so a run's cost grows with both how many turns it takes and how much each turn has to read. Caching makes the repeated part cheaper, but not free.

Money is also spent beyond the step's own calls:

- **Custom AI tools** run their own agent, with their own model calls, and possibly on a different model. Their spend is part of the run that called them.
- **Retries and resumes** are new runs, and a work item pays for every one of them.
- **Reruns** — restarting a work item's step, moving it back to an earlier status, or rerunning its tests — start a new attempt at the work item, which is paid for again.
- **Setup and automation** — planning the workflow, building tools, routing incoming messages — is real spend that is not done for any one work item.

Figures are in US dollars and cover the AI work itself: the model usage behind every agent run the thunk made.

Source: [Token Costs: what your thunk spends on AI](https://info.thunk.ai/en/articles/16948795-token-costs-what-your-thunk-spends-on-ai)

## What to require of any platform

AI lies at the heart of an AI-native agentic platform. The design-time as well as run-time platform environment must understand human intent expressed in natural language, process human-consumable content (documents, media, messages, web pages) and interact with other legacy applications that were designed for humans.



The expressive power of the AI workflow application (the "logic" of the application expressed in natural language) is also important. Enterprise workflow applications are not just question-answer systems with a search box or a chat UI. They typically involve complex interactions with information and actions from other business systems and applications. The application logic needs to be able to describe asynchronous long-running workflow processes, integrating with existing enterprise applications and databases. Read more about the application platform concepts of Thunk.AI (help article `an-overview-of-the-thunk-ai-platform`) and their expressive power.



While it is essential for the platform to be intelligent and expressive, this is not sufficient. In enterprise business scenarios, a platform for AI agent workflow applications has to meet an ambitious set of requirements and provide a broad set of capabilities.



There are five enterprise-specific **"CHARM" **tenets of an AI agent workflow application platform.






1: **Compliance:** the platform should comply with a wide variety of enterprise policies, with special consideration for AI guidelines and security concerns.

Obviously, every enterprise application platform must comply with standard IT standards. There are additional considerations when it comes to AI workflow automation platforms.

- A primary security concern is to ensure that the underlying LLM does not learn from the data and user interactions of the application.
- Since AI applications are data-heavy, compliance with data policies is very important. Many enterprises may also impose deployment constraints that require the AI agent platform to deploy and run in a sandboxed fashion in the enterprise environment.
- Since AI is making decisions and taking actions that might otherwise have been done by human employees, the AI may need to have the same "employee training" with respect to rules and policies. Some of these policies may be explicit and some are implicit (staying polite in customer communication, conformance to legal requirements, etc.).
- Access control for AI applications should distinguish between application designers, human service agents, and end-users. The programming model should clearly define the user identity with which each unit of AI logic runs. For example, if an end-user initiates an application workflow, does it run "as the end user", "as a human service agent", "as the application designer" or some other identity?
- Finally, every enterprise expects that the AI agent platform can prove these different forms of compliance in an audit process.
  

2: **Human-in-the-loop collaboration:** the platform should enable collaboration between AI agents and human service agents and/or end-users

In an enterprise system, it is essential for trust, regulatory compliance, or correctness, that certain AI actions and decisions be controlled and influenced by human-in-the-loop engagement. This might take many forms:

- In some situations, the enterprise may require that a responsible human validate and approve any work done by an AI agent.
- Some workflow applications may include some tasks performed by AI agents and some by human agents.
- In some situations, it may be the AI agent that is checking and verifying the work of the human service agent.
- Across the board, it is necessary for all AI actions and decisions to be explainable and traceable by human service agents after the fact.

The AI agent platform must provide the abstractions and mechanisms to ensure that these different human-and-AI-agent collaboration models can occur.



**3: Automation:** the platform must plan, orchestrate, and execute automatically

AI agents are valuable primarily because they can operate without a human user or human service agent driving the work and vetting the work. In other words, automation results in efficiency and productivity.

- Work should be driven not just by end-user inputs but also by change events in the enterprise environment. The platform should integrate with other business systems and trigger work when appropriate.
- The platform should provide a programming model that can register simple logic or complex multi-step workflow logic to run automatically when events occur.
- The platform needs to support fully-automated applications (the AI agent does all the work and only escalates to a human when it requires it) as well partially-automated applications (the Ai agent does some of the work and the human completes or approves it).
  

4: **Reliability:** the platform should enable correct, consistent, and predictable behavior. This is essential to establish that the AI workflow application is reliable and can be trusted to run automatically. Further, this reliability should be testable and provable to the application designer.

Generative AI models are probabilistic by design. They respond to inputs with some statistical variance. While this is a desirable feature in creative environments, it becomes a liability in enterprise environments. This problem has to be explicitly addressed and compensated for in the design of an AI agent platform.

- **Correctness:** Expectations can be explicit (based on written instructions or task definitions) or implicit (based on business logic, norms, or prior examples). The platform must uphold correctness even in scenarios where inputs vary slightly, context is only partially available, or instructions are ambiguous or under-specified. To meet this, the platform should support runtime verification of agent behavior, built-in checks and fallbacks, self-correction mechanisms, and oversight layers.
- **Consistency & Predictability:** Minor changes in inputs should not lead to drastically different outputs. The platform should ensure stability and bounded variance across executions, enabling predictable behavior suitable for enterprise environments.
- **Proof of Reliability:** The AI agent workflow platform should verifiably ensure process consistency. For example, a credit application may require a credit history check to be performed. It does not only matter if the application was “correctly” approved or rejected — it also matters that the process of checking credit history was followed and that there is evidence it was followed. The platform should also provide these controls in a quality-control/testing environment (along with versioning and reliable deployment capabilities) as well as in a post-facto audit environment.
- The platform should also provide mechanisms for designers, human agents, and end users to improve the application via interactively scoring/labeling positive and negative results. These human-in-the-loop feedback mechanisms are essential for continuous improvement, correction, and trust.
  

5: **Modularity:** the platform should enable the composition and reuse of customizable logic and content. This is essential for the scalable creation and maintenance of AI workflow applications.

Complex applications are not monolithic. The same is true for AI workflow applications. Multiple people have to work together to implement an application. Applications are built in stages and versions, using some prior capabilities and changing or adding others. A composition or modular programming model is needed. There are different levels at which modularity is valuable:

- The underlying engine of intelligence may be a single multi-modal LLM or a combination of models, general purpose or fine-tuned. In different enterprise environments, there may be requirements to work only with specific approved models. The platform should support the variety of models and the constraints on allowed models.
- The integration of existing business applications into a platform is usually a complex (API-based connectors require custom code) and fragile (prone to a number of failure modes) process for legacy application platforms. The AI agent platform needs to make this much easier, handling both the discovery of connection APIs and the data mapping work required when invoking the APIs.
- Each AI workflow application cannot be expected to be written entirely from scratch. The platform needs to provide the mechanisms for modular reuse of logic. The presence of a modular "programming" model enables the creation of an ecosystem of shareable and reusable modules. Just as traditional software programs benefit from an ecosystem of code libraries and packages that are widely reused, the same concepts have to be supported for AI "programs" written in natural language.
- As modules of AI logic are shared and reused, the platform should allow the application designer to customize and control how modular logic is used by their specific application.



These "CHARM" tenets provide an essential framework to evaluate any AI agent application platforms for enterprise adoption.

- Read about the capabilities of the Thunk.AI enterprise application platform (help article `an-overview-of-the-thunk-ai-platform`)

Source: [Enterprise requirements for an AI agent workflow platform](https://info.thunk.ai/en/articles/10105827-enterprise-requirements-for-an-ai-agent-workflow-platform)
