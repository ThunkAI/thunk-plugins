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
   "type": "diagram",
   "mermaid": "flowchart TB\npeople[\"A few people steering\"]:::human\n  agents[\"Employees and their agents\"]\n  skills[\"Skills, tools and workflows\"]\n  runtime[\"Common runtime: Thunk.AI\"]:::strong\n  data[\"Data and content systems\"]:::system\n  agents --> skills --> runtime --> data\n  people -.-> runtime\nclassDef ai fill:#626C3B,stroke:#626C3B,color:#F6EBD4\nclassDef human fill:#E8AF3B,stroke:#8D6348,color:#403011\nclassDef system fill:#EFE0C2,stroke:#8D6348,color:#403011\nclassDef pain fill:#CC914D,stroke:#8D6348,color:#403011\nclassDef strong fill:#204C8E,stroke:#204C8E,color:#FFFDF7",
   "explanations": [
    {
     "id": "people",
     "text": "They set the intent, approve at the gates, review the tests and judge the results."
    },
    {
     "id": "agents",
     "text": "Claude, Copilot, ChatGPT, chat, email and forms."
    },
    {
     "id": "skills",
     "text": "Each thunk's tools, workflow requests and plugins."
    },
    {
     "id": "runtime",
     "text": "Application model, workflow engine, AI Guardian, testing, monitoring and governance."
    },
    {
     "id": "data",
     "text": "Systems of record, databases, documents and SaaS apps."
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
   "type": "diagram",
   "mermaid": "quadrantChart\n  title Where each approach usually lands\n  x-axis \"Engineers build it\" --> \"Process owners build it\"\n  y-axis \"Demo-grade\" --> \"Production-grade\"\n  quadrant-1 \"Reliable, owned by the business\"\n  quadrant-2 \"Reliable, slow and costly\"\n  quadrant-3 \"Hard to build and trust\"\n  quadrant-4 \"Easy to start, hard to trust\"\n  \"1 Custom code\": [0.16, 0.55]\n  \"2 Vendor engineers\": [0.2, 0.7]\n  \"3 Developer tools\": [0.35, 0.35]\n  \"4 Copilots\": [0.82, 0.18]\n  \"5 Thunk.AI\": [0.85, 0.9]"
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
   "type": "diagram",
   "mermaid": "flowchart LR\nin[\"A receipt arrives\"]\n  read[\"Read the receipt\"]:::ai\n  check[\"Check the policy\"]:::ai\n  review[\"Review exceptions\"]:::human\n  file[\"File the expense\"]:::ai\n  policy[(\"Policy documents\")]:::system\n  finance[(\"Finance system\")]:::system\n  in --> read --> check\n  check -->|within policy| file\n  check -->|out of policy| review --> file\n  check -.- policy\n  file -.- finance\nclassDef ai fill:#626C3B,stroke:#626C3B,color:#F6EBD4\nclassDef human fill:#E8AF3B,stroke:#8D6348,color:#403011\nclassDef system fill:#EFE0C2,stroke:#8D6348,color:#403011\nclassDef pain fill:#CC914D,stroke:#8D6348,color:#403011\nclassDef strong fill:#204C8E,stroke:#204C8E,color:#FFFDF7",
   "explanations": [
    {
     "id": "in",
     "text": "By email, an upload or form, or an employee's agent."
    },
    {
     "id": "read",
     "text": "The AI agent extracts vendor, date, amount and category into the work item."
    },
    {
     "id": "check",
     "text": "The AI agent compares it with the expense policy."
    },
    {
     "id": "review",
     "text": "Only when it is out of policy: a person decides whether to allow it."
    },
    {
     "id": "file",
     "text": "The AI agent records it and tells the employee."
    },
    {
     "id": "policy",
     "text": "A connection the policy check reads."
    },
    {
     "id": "finance",
     "text": "A connection the filing step writes to."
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
   "type": "diagram",
   "mermaid": "flowchart LR\nchoose[\"Choose\"] --> redesign[\"Redesign\"] --> build[\"Build and test\"] --> prove[\"Prove it: 2-3 months\"]:::strong --> widen[\"Widen: ongoing\"]\nclassDef ai fill:#626C3B,stroke:#626C3B,color:#F6EBD4\nclassDef human fill:#E8AF3B,stroke:#8D6348,color:#403011\nclassDef system fill:#EFE0C2,stroke:#8D6348,color:#403011\nclassDef pain fill:#CC914D,stroke:#8D6348,color:#403011\nclassDef strong fill:#204C8E,stroke:#204C8E,color:#FFFDF7",
   "explanations": [
    {
     "id": "choose",
     "text": "Pick a process people depend on, name the person who steers it, and agree what success looks like."
    },
    {
     "id": "redesign",
     "text": "Start from the outcome, not today's steps, and decide which decisions need a person."
    },
    {
     "id": "build",
     "text": "Real past cases become tests, the Forward Deployed Agent builds the thunk, and the tests run until they pass."
    },
    {
     "id": "prove",
     "text": "A proof of concept on real cases: review the design and results, run with approval gates on, measure before and after."
    },
    {
     "id": "widen",
     "text": "Remove gates the evidence supports, publish to employees' agents, and reuse connections and tools in the next process."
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
