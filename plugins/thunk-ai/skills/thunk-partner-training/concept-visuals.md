<!-- contents list, written by `yarn skills:package`: do not edit -->
This file is longer than one read may return. A truncated read keeps the start and the end and
drops the middle. If you see a "truncated" notice, you already have this guide and the end of
the file: use the contents below to fetch only a dropped heading you still need. Each such read:
150 lines max. Do not page the whole file, and do not fetch several ranges in one turn. Slug
tables of help articles are an index — read 1–3 articles per task through the FDA MCP, one
article per call, not the whole table.

Contents (line numbers in this file):
- five-crews: lines 22-78
- token-os: lines 79-120
- options: lines 121-216
- anatomy: lines 217-335
- journey: lines 336-376
<!-- end of contents list -->

# Concept visuals

Five general pictures, drawn from Thunk.AI's published guides. Each block below is ready to pass to the FDA MCP's
`show_visual` tool (add your `sessionId`). Adapt one to the leader's own team when that helps.

## five-crews

```json
{
 "title": "Token-Powered Applications",
 "blocks": [
  {
   "type": "text",
   "text": "The architects, developers, users and support crews become AI agents that build, run and manage the application. A person steers."
  },
  {
   "type": "table",
   "columns": [
    "The old way: five crews of people",
    "The new way: a person steers"
   ],
   "rows": [
    {
     "cells": [
      "Designers decide what the application should do",
      "A person steers: the purpose, the rules, and whether the result is right"
     ]
    },
    {
     "cells": [
      "Architects design how it is built",
      "Agents build it: design the steps, write the tools and the tests"
     ]
    },
    {
     "cells": [
      "Developers build it, in code",
      "Agents build it, from the person's description"
     ]
    },
    {
     "cells": [
      "Employees learn its screens and do the work in it",
      "Agents run it: carry out every case, end to end"
     ]
    },
    {
     "cells": [
      "Support teams watch it, diagnose it and fix it",
      "Agents manage it: watch for errors, diagnose and fix them"
     ]
    }
   ]
  },
  {
   "type": "text",
   "text": "The old way's cost and capacity scale with headcount; the new way's with tokens."
  }
 ]
}
```

## token-os

```json
{
 "title": "The Token-Powered Operating System",
 "blocks": [
  {
   "type": "layers",
   "items": [
    {
     "label": "A few people steering",
     "kind": "person",
     "explanation": "They set the intent, approve at the gates, review the tests and judge the results."
    },
    {
     "label": "Employees and their agents",
     "explanation": "Claude, Copilot, ChatGPT, chat, email and forms."
    },
    {
     "label": "Skills, tools and workflows",
     "explanation": "Each thunk's tools, workflow requests and plugins."
    },
    {
     "label": "Common runtime: Thunk.AI",
     "emphasis": true,
     "explanation": "Application model, workflow engine, AI Guardian, testing, monitoring and governance."
    },
    {
     "label": "Data and content systems",
     "kind": "system",
     "explanation": "Systems of record, databases, documents and SaaS apps."
    }
   ]
  },
  {
   "type": "text",
   "text": "Applications run on one shared platform layer. Each application holds only its intent; Thunk.AI is the common runtime for them."
  }
 ]
}
```

## options

```json
{
 "title": "The Options for Agentic Automation",
 "blocks": [
  {
   "type": "quadrant",
   "title": "Where each approach usually lands",
   "axes": {
    "x": [
     "Engineers build it",
     "Process owners build it"
    ],
    "y": [
     "Demo-grade",
     "Production-grade"
    ]
   },
   "quadrants": [
    "Reliable, owned by the business",
    "Reliable, slow and costly",
    "Hard to build and trust",
    "Easy to start, hard to trust"
   ],
   "points": [
    {
     "label": "1 Custom code",
     "x": 0.16,
     "y": 0.55
    },
    {
     "label": "2 Vendor engineers",
     "x": 0.2,
     "y": 0.7
    },
    {
     "label": "3 Developer tools",
     "x": 0.35,
     "y": 0.35
    },
    {
     "label": "4 Copilots",
     "x": 0.82,
     "y": 0.18
    },
    {
     "label": "5 Thunk.AI",
     "x": 0.85,
     "y": 0.9
    }
   ]
  },
  {
   "type": "table",
   "columns": [
    "Approach",
    "What you get"
   ],
   "rows": [
    {
     "cells": [
      "1. Custom code and agent frameworks",
      "Full control; your engineers own reliability, testing and upkeep"
     ]
    },
    {
     "cells": [
      "2. Vendor forward-deployed engineers",
      "Works for one workflow; every change waits for the vendor"
     ]
    },
    {
     "cells": [
      "3. Developer workflow tools with AI steps",
      "Visual building, but technical, and AI is one integration among many"
     ]
    },
    {
     "cells": [
      "4. Copilots and assistant-builders",
      "Quick for personal and single-agent tasks; results vary from run to run"
     ]
    },
    {
     "cells": [
      "5. AI workflow platform (Thunk.AI)",
      "No-code workflows of agent steps, reliability built into the runtime, and the Forward Deployed Agent to build them"
     ]
    }
   ]
  }
 ]
}
```

## anatomy

```json
{
 "title": "Anatomy of a Thunk",
 "blocks": [
  {
   "type": "text",
   "text": "A thunk is an AI workflow that runs one business process, step by step, for each work item. Here the work item is one expense receipt. Click a box."
  },
  {
   "type": "flow",
   "steps": [
    {
     "id": "in",
     "label": "A receipt arrives",
     "explanation": "By email, an upload or form, or an employee's agent."
    },
    {
     "id": "read",
     "label": "Read the receipt",
     "kind": "agent",
     "explanation": "The AI agent extracts vendor, date, amount and category into the work item."
    },
    {
     "id": "check",
     "label": "Check the policy",
     "kind": "agent",
     "explanation": "The AI agent compares it with the expense policy."
    },
    {
     "id": "review",
     "label": "Review exceptions",
     "kind": "person",
     "explanation": "Only when it is out of policy: a person decides whether to allow it."
    },
    {
     "id": "file",
     "label": "File the expense",
     "kind": "agent",
     "explanation": "The AI agent records it and tells the employee."
    },
    {
     "id": "policy",
     "label": "Policy documents",
     "kind": "system",
     "explanation": "A connection the policy check reads."
    },
    {
     "id": "finance",
     "label": "Finance system",
     "kind": "system",
     "explanation": "A connection the filing step writes to."
    }
   ],
   "links": [
    {
     "from": "in",
     "to": "read"
    },
    {
     "from": "read",
     "to": "check"
    },
    {
     "from": "check",
     "to": "file",
     "label": "within policy"
    },
    {
     "from": "check",
     "to": "review",
     "label": "out of policy"
    },
    {
     "from": "review",
     "to": "file"
    },
    {
     "from": "check",
     "to": "policy"
    },
    {
     "from": "file",
     "to": "finance"
    }
   ]
  },
  {
   "type": "table",
   "columns": [
    "Person",
    "What they do"
   ],
   "rows": [
    {
     "cells": [
      "Process owner",
      "Steers and approves the design"
     ]
    },
    {
     "cells": [
      "Reviewer",
      "Handles exceptions"
     ]
    },
    {
     "cells": [
      "Employees",
      "Send receipts and get answers"
     ]
    }
   ]
  }
 ]
}
```

## journey

```json
{
 "title": "From Idea to Production",
 "blocks": [
  {
   "type": "stages",
   "items": [
    {
     "label": "Choose",
     "explanation": "Pick a process people depend on, name the person who steers it, and agree what success looks like."
    },
    {
     "label": "Redesign",
     "explanation": "Start from the outcome, not today's steps, and decide which decisions need a person."
    },
    {
     "label": "Build and test",
     "explanation": "Real past cases become tests, the Forward Deployed Agent builds the thunk, and the tests run until they pass."
    },
    {
     "label": "Prove it",
     "value": "2-3 months",
     "emphasis": true,
     "explanation": "A proof of concept on real cases: review the design and results, run with approval gates on, measure before and after."
    },
    {
     "label": "Widen",
     "value": "ongoing",
     "explanation": "Remove gates the evidence supports, publish to employees' agents, and reuse connections and tools in the next process."
    }
   ]
  },
  {
   "type": "text",
   "text": "The path for each process."
  }
 ]
}
```
