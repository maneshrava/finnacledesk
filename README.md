<div align="center">

<!-- Hero Banner -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maneshrava/finnacledesk/main/.github/assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/maneshrava/finnacledesk/main/.github/assets/banner-light.svg">
  <img alt="FinnacleDesk - AI-Powered Finance Help Desk" src="https://raw.githubusercontent.com/maneshrava/finnacledesk/main/.github/assets/banner-dark.svg" width="100%">
</picture>

<h3>AI-Powered Finance Help Desk</h3>
<p>RAG-Based Policy Search · Agentic AI Workflows · Automated Expense Management</p>

<!-- Badges -->
<p>
  <img src="https://img.shields.io/badge/python-3.12+-2563EB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12+">
  <img src="https://img.shields.io/badge/FastAPI-2563EB?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Gemini-3.5%20Flash-38BDF8?style=for-the-badge&logo=google&logoColor=white" alt="Gemini">
  <img src="https://img.shields.io/badge/LangGraph-1.2+-1E3A8A?style=for-the-badge&logo=langchain&logoColor=white" alt="LangGraph">
</p>

<p>
  <img src="https://img.shields.io/badge/ChromaDB-Vector%20Search-3B82F6?style=for-the-badge" alt="ChromaDB">
  <img src="https://img.shields.io/badge/MCP-Tool%20Protocol-2563EB?style=for-the-badge" alt="MCP">
  <img src="https://img.shields.io/badge/LangSmith-Tracing-38BDF8?style=for-the-badge" alt="LangSmith">
</p>

---

</div>

## 📋 Overview

**FinnacleDesk** is an intelligent finance help desk that combines **retrieval-augmented generation (RAG)**, **agentic AI workflows**, and **automated rule evaluation** to streamline employee finance inquiries and expense claim processing.

<table>
<tr>
<td width="50%">

### 🎯 What It Does

- Answers finance policy questions with **semantic search** over company handbooks
- Retrieves **employee-specific expense claims** through secure MCP tools
- Processes **receipt images** to extract structured data via Gemini Vision
- **Automatically evaluates** expense claims against business rules
- Generates **cryptographically signed** manager approval links
- Maintains **strict employee data isolation** and audit trails

</td>
<td width="50%">

### 🏗️ Built With

- **LangGraph** agentic AI orchestration
- **ChromaDB** vector search with Gemini embeddings
- **MCP (Model Context Protocol)** for secure tools
- **FastAPI** async web framework
- **SQLite** for claims and approvals
- **Pytest** with record/replay AI evaluations

</td>
</tr>
</table>

<div align="center">

### 🔗 Quick Links

[Installation](#-installation) · [Architecture](#-system-architecture) · [How It Works](#-how-it-works) · [Security](#-security-and-reliability) · [Testing](#-testing-and-evaluation)

</div>

---

## ✨ Key Features

<table>
<tr>
<td width="50%" valign="top">

### 🔍 RAG-Based Policy Search

```
User: "What is my meal limit?"
     ↓
ChromaDB Vector Search
     ↓
Top 5 Handbook Passages
     ↓
Gemini with Citations
     ↓
Answer: "Grade 3: ₹2,500 (FIN-001)"
```

- Semantic search with **cosine similarity**
- **Citation-backed answers** with rule IDs
- **Confidence scoring**: Verified / Partial / Unsure
- Automatic **hallucination detection**

</td>
<td width="50%" valign="top">

### 🤖 Agentic AI Workflow

```
Message → LangGraph → AI decides tools
                 ↓
         [search_handbook]
         [get_my_expense_claims]
                 ↓
         MCP Server executes
                 ↓
         Results → AI → Answer
```

- **LangGraph StateGraph** orchestration
- AI-driven **tool selection**
- Multi-turn reasoning with **up to 4 AI calls**
- Full **LangSmith tracing**

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🧾 Receipt Processing

**Upload → OCR → Confirm → Decide**

- **Gemini Vision** extracts vendor, date, amount
- **Interactive confirmation** workflow
- Plain-text corrections: `"vendor Cafe Aroma"`
- **3-attempt retry** logic with tenacity

**Supported formats:** PNG, JPEG, WebP

</td>
<td width="50%" valign="top">

### ⚖️ Automated Rule Evaluation

**Three rules applied in order:**

| Rule | Check | Outcome |
|------|-------|---------|
| **FIN-001** | Meal limit | Auto-approve / Manager review |
| **FIN-003** | 30-day deadline | Auto-refuse if expired |
| **FIN-008** | Duplicate vendor+date | Auto-refuse if duplicate |

**Decision engine:** Pure Python, no AI calls

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🔐 Security Architecture

**Three-layer employee data isolation:**

1. **Pre-AI Guard** blocks other employee IDs
2. **MCP Metadata** passes ID invisibly
3. **Zero-argument tools** prevent ID injection

**Example:**
```
User E017: "Show E012's claims"
→ Refused before AI call (0 tokens)
```

</td>
<td width="50%" valign="top">

### ✅ Manager Approvals

**HMAC-SHA256 signed links:**

```
EXP-0035.approve.1795755245.{signature}
```

- **48-hour expiry** validation
- **First-click-wins** SQL concurrency control
- No replay attacks (expiry stored in DB)
- Automatic link generation for manager review

</td>
</tr>
<tr>
<td colspan="2">

### 🧪 AI Evaluation Pipeline

**14 scenario-based tests** with record/replay mode:

- Handbook search with citations
- Off-topic detection
- Hallucination detection (invented rule IDs)
- Employee data isolation
- Receipt OCR accuracy
- Rule evaluation correctness
- Manager approval workflows
- Hidden instruction injection attempts

**CI/CD:** GitHub Actions runs all evals in **replay mode** (no API key needed, deterministic results)

</td>
</tr>
</table>

---

## 🏗️ System Architecture

<div align="center">

```mermaid
%%{init: {'theme':'dark', 'themeVariables': { 'primaryColor':'#1E3A8A', 'primaryTextColor':'#E0F2FE', 'primaryBorderColor':'#3B82F6', 'lineColor':'#38BDF8', 'secondaryColor':'#0F172A', 'tertiaryColor':'#2563EB', 'background':'#020617', 'mainBkg':'#0F172A', 'secondBkg':'#1E3A8A', 'border1':'#3B82F6', 'border2':'#2563EB'}}}%%
graph TB
    subgraph "🌐 Frontend"
        UI[Web UI<br/>React-like Components]
    end

    subgraph "⚡ FastAPI Backend"
        API[main.py<br/>API Server]
        Handler[handler.py<br/>Message Router]
        Guard[guard.py<br/>Security Layer]
        Receipt[receipt_flow.py<br/>Receipt Workflow]
    end

    subgraph "🤖 AI Agent Layer"
        Agent[agent.py<br/>LangGraph Agent]
        Tools[model_tools.py<br/>Gemini Interface]
        MCP[mcp_runtime.py<br/>MCP Client]
    end

    subgraph "🔧 MCP Server Process"
        Server[FastMCP Server]
        Search[search_handbook]
        Claims[get_my_expense_claims]
    end

    subgraph "💾 Data Layer"
        Chroma[(ChromaDB<br/>Vector Index)]
        DB[(SQLite<br/>Claims DB)]
        CSV[Employees CSV]
    end

    subgraph "☁️ AI Services"
        Gemini[Google Gemini<br/>3.5 Flash Lite]
        Embed[Gemini Embeddings]
        LS[LangSmith Tracing]
    end

    UI -->|POST /api/chat| API
    API --> Handler
    Handler --> Guard
    Handler --> Receipt
    Handler --> Agent
    Agent --> Tools
    Tools --> MCP
    MCP -->|stdio IPC| Server
    Server --> Search
    Server --> Claims
    Search --> Chroma
    Claims --> DB
    Receipt --> DB
    Handler --> CSV
    Tools --> Gemini
    Chroma --> Embed
    Tools --> LS

    style UI fill:#1E3A8A,stroke:#3B82F6,stroke-width:2px,color:#E0F2FE
    style Agent fill:#2563EB,stroke:#38BDF8,stroke-width:2px,color:#E0F2FE
    style Server fill:#1E3A8A,stroke:#3B82F6,stroke-width:2px,color:#E0F2FE
    style Gemini fill:#0F172A,stroke:#38BDF8,stroke-width:2px,color:#7DD3FC
```

</div>

### Component Responsibilities

<table>
<tr>
<th width="20%">Component</th>
<th width="40%">Purpose</th>
<th width="40%">Key Technologies</th>
</tr>
<tr>
<td><strong>FastAPI Server</strong></td>
<td>HTTP API for chat interface and manager approval pages</td>
<td>Async endpoints, Pydantic validation, static files</td>
</tr>
<tr>
<td><strong>Handler</strong></td>
<td>Routes messages: receipts → workflow, text → guard → agent</td>
<td>Employee CSV lookup, citation extraction, refusal logic</td>
</tr>
<tr>
<td><strong>Guard</strong></td>
<td>Pre-AI security: blocks queries for other employees' data</td>
<td>Regex pattern matching for employee IDs</td>
</tr>
<tr>
<td><strong>LangGraph Agent</strong></td>
<td>Orchestrates multi-turn AI reasoning with tool calls</td>
<td>StateGraph, conditional routing, token tracking</td>
</tr>
<tr>
<td><strong>MCP Server</strong></td>
<td>Isolates tools in separate process; enforces employee ID in metadata</td>
<td>FastMCP, stdio transport, metadata security</td>
</tr>
<tr>
<td><strong>ChromaDB</strong></td>
<td>Vector search over finance handbook (cosine similarity)</td>
<td>Persistent storage, HNSW index, Gemini embeddings</td>
</tr>
<tr>
<td><strong>SQLite</strong></td>
<td>Stores claims, checks, approval requests, waiting receipts</td>
<td>Foreign keys, transactions, guarded updates</td>
</tr>
<tr>
<td><strong>Gemini 3.5 Flash Lite</strong></td>
<td>Answers questions, reads receipts, selects tools</td>
<td>Function calling, vision API, embeddings</td>
</tr>
<tr>
<td><strong>LangSmith</strong></td>
<td>Traces every message for observability and debugging</td>
<td>Automatic context propagation, token metrics</td>
</tr>
</table>

---

## 🔄 How It Works

### 1️⃣ Policy Question Workflow

<details open>
<summary><strong>Click to expand sequence diagram</strong></summary>

<div align="center">

```mermaid
%%{init: {'theme':'dark', 'themeVariables': { 'actorBkg':'#1E3A8A', 'actorBorder':'#3B82F6', 'actorTextColor':'#E0F2FE', 'actorLineColor':'#38BDF8', 'signalColor':'#7DD3FC', 'signalTextColor':'#E0F2FE', 'labelBoxBkgColor':'#0F172A', 'labelBoxBorderColor':'#3B82F6', 'labelTextColor':'#E0F2FE', 'loopTextColor':'#E0F2FE', 'noteBkgColor':'#1E3A8A', 'noteBorderColor':'#38BDF8', 'noteTextColor':'#E0F2FE', 'activationBkgColor':'#2563EB', 'activationBorderColor':'#3B82F6', 'sequenceNumberColor':'#E0F2FE'}}}%%
sequenceDiagram
    participant User
    participant Handler
    participant Agent
    participant MCP
    participant ChromaDB
    participant Gemini

    User->>Handler: "What is my meal limit?"
    Handler->>Agent: Start LangGraph
    Agent->>Gemini: Analyze question + tools
    Gemini->>Agent: Call search_handbook
    Agent->>MCP: search_handbook("meal limit")
    MCP->>ChromaDB: Embed query + vector search
    ChromaDB->>MCP: 5 passages with scores
    MCP->>Agent: JSON passages with rule IDs
    Agent->>Gemini: Passages + question
    Gemini->>Agent: Answer citing FIN-001
    Agent->>Handler: Reply with citations
    Handler->>User: Answer + confidence + sources
```

</div>

**Flow steps:**
1. User asks finance policy question
2. Guard checks for employee ID injection (pre-AI security)
3. LangGraph agent starts; Gemini decides to search handbook
4. MCP server embeds question and queries ChromaDB (cosine similarity)
5. Top 5 passages returned with rule IDs and relevance scores
6. Gemini generates answer citing rule IDs from passages
7. Handler validates citations and calculates confidence:
   - **Verified** (score ≥ 0.7): high-confidence match
   - **Partial** (score < 0.7): low-confidence match
   - **Unsure**: search ran but answer cites no rules
8. Response includes answer, cited passages, and confidence level

</details>

---

### 2️⃣ Expense Claim Inquiry Workflow

<details>
<summary><strong>Click to expand sequence diagram</strong></summary>

<div align="center">

```mermaid
%%{init: {'theme':'dark', 'themeVariables': { 'actorBkg':'#1E3A8A', 'actorBorder':'#3B82F6', 'actorTextColor':'#E0F2FE', 'actorLineColor':'#38BDF8', 'signalColor':'#7DD3FC', 'signalTextColor':'#E0F2FE', 'labelBoxBkgColor':'#0F172A', 'labelBoxBorderColor':'#3B82F6', 'labelTextColor':'#E0F2FE', 'loopTextColor':'#E0F2FE', 'noteBkgColor':'#1E3A8A', 'noteBorderColor':'#38BDF8', 'noteTextColor':'#E0F2FE', 'activationBkgColor':'#2563EB', 'activationBorderColor':'#3B82F6', 'sequenceNumberColor':'#E0F2FE'}}}%%
sequenceDiagram
    participant User
    participant Guard
    participant Agent
    participant MCP
    participant SQLite

    User->>Guard: "Show my claims"
    Guard->>Guard: Check for other employee IDs
    Guard->>Agent: OK (no E0XX found)
    Agent->>MCP: get_my_expense_claims()
    Note over MCP: Employee ID from request metadata
    MCP->>SQLite: SELECT * WHERE employee_id = ?
    SQLite->>MCP: User's claims only
    MCP->>Agent: JSON claim list
    Agent->>User: Claims with status_words
```

</div>

**Security layers:**
1. **Guard Layer**: Rejects queries containing other employee IDs before AI call
2. **MCP Metadata**: Employee ID passed in request `_meta`, invisible to AI model
3. **Tool Design**: `get_my_expense_claims` accepts **no arguments**—AI cannot specify an employee ID
4. **Database Query**: SQLite query filters by employee ID from metadata

</details>

---

### 3️⃣ Receipt Processing and Claim Decision

<details>
<summary><strong>Click to expand sequence diagram</strong></summary>

<div align="center">

```mermaid
%%{init: {'theme':'dark', 'themeVariables': { 'actorBkg':'#1E3A8A', 'actorBorder':'#3B82F6', 'actorTextColor':'#E0F2FE', 'actorLineColor':'#38BDF8', 'signalColor':'#7DD3FC', 'signalTextColor':'#E0F2FE', 'labelBoxBkgColor':'#0F172A', 'labelBoxBorderColor':'#3B82F6', 'labelTextColor':'#E0F2FE', 'loopTextColor':'#E0F2FE', 'noteBkgColor':'#1E3A8A', 'noteBorderColor':'#38BDF8', 'noteTextColor':'#E0F2FE', 'activationBkgColor':'#2563EB', 'activationBorderColor':'#3B82F6', 'sequenceNumberColor':'#E0F2FE'}}}%%
sequenceDiagram
    participant User
    participant Handler
    participant Gemini
    participant Engine
    participant SQLite
    participant Manager

    User->>Handler: Upload receipt image
    Handler->>Gemini: OCR with Vision API
    Gemini->>Handler: {vendor, date, amount, category}
    Handler->>SQLite: Save waiting claim
    Handler->>User: Confirm values or correct
    User->>Handler: "Yes, file it"
    Handler->>Engine: Evaluate rules
    Engine->>SQLite: Check earlier claims
    Engine->>Handler: Decision + checks
    alt Auto-approved
        Handler->>SQLite: Save as approved (AUTO-001)
        Handler->>User: Approved with rule details
    else Auto-refused
        Handler->>SQLite: Save as refused (rule ID)
        Handler->>User: Refused with reason
    else Manager review
        Handler->>SQLite: Save as manager_review
        Handler->>Manager: Send signed approval links
        Handler->>User: Marked for manager review
    end
```

</div>

**Rules applied (in order):**
1. **FIN-001 Meal Limit**: Amount ≤ grade-based limit → Pass or manager review
2. **FIN-003 Deadline**: Expense ≤ 30 days old → Pass or refuse
3. **FIN-008 Duplicate**: No earlier claim with same vendor + date → Pass or refuse

**Outcomes:**
- **Auto-approved (AUTO-001)**: All rules pass
- **Auto-refused (rule ID)**: Duplicate or deadline breach
- **Manager review**: Over limit or missing grade data

</details>

---

### 4️⃣ Manager Approval Link Workflow

<details>
<summary><strong>Click to expand sequence diagram</strong></summary>

<div align="center">

```mermaid
%%{init: {'theme':'dark', 'themeVariables': { 'actorBkg':'#1E3A8A', 'actorBorder':'#3B82F6', 'actorTextColor':'#E0F2FE', 'actorLineColor':'#38BDF8', 'signalColor':'#7DD3FC', 'signalTextColor':'#E0F2FE', 'labelBoxBkgColor':'#0F172A', 'labelBoxBorderColor':'#3B82F6', 'labelTextColor':'#E0F2FE', 'loopTextColor':'#E0F2FE', 'noteBkgColor':'#1E3A8A', 'noteBorderColor':'#38BDF8', 'noteTextColor':'#E0F2FE', 'activationBkgColor':'#2563EB', 'activationBorderColor':'#3B82F6', 'sequenceNumberColor':'#E0F2FE'}}}%%
sequenceDiagram
    participant System
    participant Manager
    participant DB
    participant Employee

    System->>System: Generate HMAC-signed links
    Note over System: EXP-0035.approve.1795755245.{signature}
    System->>Manager: Email Approve + Reject links
    Manager->>System: Click Approve link
    System->>System: Verify signature + expiry
    System->>DB: UPDATE WHERE claim_id = ? AND status = 'manager_review'
    alt First click (rowcount = 1)
        DB->>System: Row updated
        System->>Manager: "Decision recorded: approved"
    else Already decided (rowcount = 0)
        DB->>System: No rows updated
        System->>Manager: "Already recorded"
    end
    System->>Employee: Status now shows "approved by your manager"
```

</div>

**Security features:**
- **HMAC-SHA256 signatures** using secret key in `data/approval.key`
- **Expiry validation**: 48-hour window, checked against stored expiry in database
- **First-click-wins concurrency**: Guarded SQL `UPDATE` ensures only one decision recorded
- **No replay attacks**: Expiry timestamp stored in DB; old links with same claim ID rejected

</details>

---

## 🛠️ Technology Stack

<table>
<tr>
<th width="20%">Technology</th>
<th width="15%">Version</th>
<th width="30%">Purpose</th>
<th width="35%">Implementation</th>
</tr>
<tr>
<td><img src="https://img.shields.io/badge/Python-2563EB?style=flat&logo=python&logoColor=white"> <strong>Python</strong></td>
<td>3.12+</td>
<td>Core language</td>
<td>Type hints, async/await, structured concurrency</td>
</tr>
<tr>
<td><img src="https://img.shields.io/badge/FastAPI-2563EB?style=flat&logo=fastapi&logoColor=white"> <strong>FastAPI</strong></td>
<td>Latest</td>
<td>Web framework</td>
<td>Async endpoints, Pydantic validation, static files</td>
</tr>
<tr>
<td><img src="https://img.shields.io/badge/Gemini-38BDF8?style=flat&logo=google&logoColor=white"> <strong>Google Gemini</strong></td>
<td>3.5 Flash Lite</td>
<td>LLM reasoning</td>
<td>Text generation, vision OCR, embeddings</td>
</tr>
<tr>
<td><img src="https://img.shields.io/badge/LangGraph-1E3A8A?style=flat&logo=langchain&logoColor=white"> <strong>LangGraph</strong></td>
<td>1.2.16</td>
<td>Agent orchestration</td>
<td>StateGraph, multi-turn tool calls, conditional routing</td>
</tr>
<tr>
<td><img src="https://img.shields.io/badge/MCP-2563EB?style=flat"> <strong>MCP (FastMCP)</strong></td>
<td>1.30.0</td>
<td>Tool protocol</td>
<td>Server-side tools, metadata-based security</td>
</tr>
<tr>
<td><img src="https://img.shields.io/badge/ChromaDB-3B82F6?style=flat"> <strong>ChromaDB</strong></td>
<td>1.5.9</td>
<td>Vector database</td>
<td>Cosine similarity search, persistent storage</td>
</tr>
<tr>
<td><img src="https://img.shields.io/badge/LangSmith-38BDF8?style=flat"> <strong>LangSmith</strong></td>
<td>Latest</td>
<td>Observability</td>
<td>Tracing, token usage, latency tracking</td>
</tr>
<tr>
<td><img src="https://img.shields.io/badge/SQLite-2563EB?style=flat&logo=sqlite&logoColor=white"> <strong>SQLite</strong></td>
<td>3.x</td>
<td>Relational database</td>
<td>Claims, checks, approvals, waiting receipts</td>
</tr>
<tr>
<td><img src="https://img.shields.io/badge/Pytest-1E3A8A?style=flat&logo=pytest&logoColor=white"> <strong>Pytest</strong></td>
<td>9.2.0</td>
<td>Testing framework</td>
<td>Unit tests, evals, coverage reporting</td>
</tr>
<tr>
<td><img src="https://img.shields.io/badge/Uvicorn-3B82F6?style=flat"> <strong>Uvicorn</strong></td>
<td>Latest</td>
<td>ASGI server</td>
<td>Development server with hot reload</td>
</tr>
</table>

---

## 📁 Project Structure

<details>
<summary><strong>Click to expand directory tree</strong></summary>

```
FinnacleDesk/
│
├── 🌐 Web Server
│   ├── main.py                    # FastAPI server: /api/chat, /api/employees, /approve
│   ├── handler.py                 # Message router: receipts, guard, agent
│   └── approval_pages.py          # Manager approval UI routes
│
├── 🤖 AI Agent
│   ├── agent.py                   # LangGraph agent: model + tool loop
│   ├── model_tools.py             # Gemini interface and tool helpers
│   ├── mcp_runtime.py             # MCP client runtime (stdio connection)
│   └── model_mode.py              # Record/replay mode for deterministic tests
│
├── 🔐 Security & Validation
│   ├── guard.py                   # Pre-AI security: block other employee IDs
│   └── links.py                   # HMAC token signing and verification
│
├── 🧾 Receipt Processing
│   ├── receipt_flow.py            # Receipt workflow: read, confirm, correct, cancel
│   └── receipt_reader.py          # Gemini Vision OCR with retry logic
│
├── ⚖️ Claim Decision
│   ├── claim_decision.py          # Rule engine orchestrator
│   ├── claim_rules.py             # Decision logic: FIN-001, FIN-003, FIN-008
│   └── claims_store.py            # SQLite claims database interface
│
├── ✅ Manager Approvals
│   ├── approvals.py               # Approval links and decision recording
│   └── approval_pages.py          # FastAPI routes for manager UI
│
├── 🔍 Handbook Search
│   ├── handbook_search.py         # ChromaDB search interface
│   └── build_index.py             # Build vector index from handbook
│
├── 🛠️ MCP Server
│   └── finnacle_mcp_server/
│       ├── __init__.py
│       └── server.py              # MCP tools: search_handbook, get_my_expense_claims
│
├── 🎨 Frontend
│   └── ui/
│       ├── index.html             # Chat interface (Markdown, image upload)
│       └── assets/                # CSS, JS, fonts
│
├── 💾 Data
│   ├── data/
│   │   ├── employees.csv          # Employee roster with grades
│   │   ├── claims.db              # SQLite database (auto-created)
│   │   └── approval.key           # HMAC secret key (auto-created)
│   ├── handbook/
│   │   └── finance-policy.md      # FinWorks Finance Policy
│   └── chroma_data/               # ChromaDB vector index (auto-created)
│
├── 🧪 Testing
│   ├── tests/                     # Unit tests for core logic
│   └── evals/
│       ├── scenarios.yaml         # 14 declarative test cases
│       ├── test_evals.py          # Pytest runner with eval logic
│       └── recordings/            # Recorded AI responses for replay
│
├── ⚙️ Configuration
│   ├── .github/workflows/
│   │   └── evals.yml              # CI: Run evals in replay mode
│   ├── pyproject.toml             # Dependencies and project metadata
│   ├── .env.example               # Environment variable template
│   └── SETUP.md                   # Detailed setup instructions
│
└── 🛠️ Utilities
    ├── gemini_client.py           # Gemini client singleton
    ├── app_now.py                 # Business date (never system clock)
    ├── check.py                   # Validation script for setup
    └── ask.py                     # CLI tool for testing chat API
```

</details>

---

## 🚀 Installation

### Prerequisites

<table>
<tr>
<td width="30%"><strong>Python 3.12+</strong></td>
<td width="70%">Core runtime environment</td>
</tr>
<tr>
<td><strong>uv package manager</strong></td>
<td><a href="https://docs.astral.sh/uv/getting-started/installation/">Install uv</a></td>
</tr>
<tr>
<td><strong>Gemini API key</strong></td>
<td><a href="https://aistudio.google.com/app/apikey">Get API key</a></td>
</tr>
<tr>
<td><strong>LangSmith API key</strong></td>
<td><a href="https://smith.langchain.com/settings">Get API key</a> (optional, for tracing)</td>
</tr>
</table>

### Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/maneshrava/finnacledesk.git
cd finnacledesk

# 2. Create environment file
cp .env.example .env

# 3. Edit .env and add your API keys
# GEMINI_API_KEY=your_gemini_key_here
# LANGSMITH_API_KEY=your_langsmith_key_here

# 4. Install dependencies
uv sync

# 5. Build the handbook vector index
uv run build_index.py

# 6. Verify setup
uv run check.py

# 7. Start the server
uv run main.py
```

**Access the application:**

<table>
<tr>
<td width="30%"><strong>🌐 Web UI</strong></td>
<td width="70%"><code>http://127.0.0.1:8000</code></td>
</tr>
<tr>
<td><strong>📚 API Docs</strong></td>
<td><code>http://127.0.0.1:8000/docs</code></td>
</tr>
</table>

### CLI Testing

```bash
# Ask a question as employee E012
uv run ask.py "What is my meal limit?" --as E012

# Continue a conversation
uv run ask.py "What about Grade 2 employees?" --as E012 --continue

# Check your expense claims
uv run ask.py "Show my claims" --as E017
```

### Manager Approval Testing

```bash
# List claims waiting for manager review
uv run approvals.py list

# Decide using an approval link
uv run approvals.py decide "http://127.0.0.1:8000/approve?t=EXP-0035.approve...."
```

---

## ⚙️ Environment Configuration

Create a `.env` file in the project root (copy from `.env.example`):

<table>
<tr>
<th width="25%">Variable</th>
<th width="40%">Purpose</th>
<th width="35%">Example</th>
</tr>
<tr>
<td><code>GEMINI_API_KEY</code></td>
<td>Google Gemini API access</td>
<td><code>AIza...</code></td>
</tr>
<tr>
<td><code>LANGSMITH_API_KEY</code></td>
<td>LangSmith tracing (optional)</td>
<td><code>lsv2_pt_...</code></td>
</tr>
<tr>
<td><code>LANGSMITH_TRACING</code></td>
<td>Enable LangSmith</td>
<td><code>true</code></td>
</tr>
<tr>
<td><code>LANGSMITH_PROJECT</code></td>
<td>LangSmith project name</td>
<td><code>finnacledesk</code></td>
</tr>
<tr>
<td><code>APP_NOW</code></td>
<td>Business "today" for rule evaluation</td>
<td><code>2026-12-09T14:45:00+05:30</code></td>
</tr>
<tr>
<td><code>MODEL_MODE</code></td>
<td>Eval mode: live, record, or replay</td>
<td><code>live</code></td>
</tr>
</table>

> ⚠️ **Important:** Never commit `.env` to version control. `APP_NOW` is required for date-based rule evaluation.

---

## 🔐 Security and Reliability

### Three-Layer Employee Data Isolation

<table>
<tr>
<td width="30%">

#### Layer 1: Pre-AI Guard

</td>
<td width="70%">

Runs before any AI call. Blocks queries containing other employee IDs using regex (`E\d{3,4}`). Zero AI cost for rejected queries.

```python
User E017: "Show me E012's claims"
→ Guard refuses before AI call: "Only your own claims"
→ Zero tokens spent, zero risk
```

</td>
</tr>
<tr>
<td>

#### Layer 2: MCP Metadata

</td>
<td>

Employee ID passed in `request_context.meta.asker_id`, never in tool arguments visible to AI model. MCP server extracts ID from metadata.

</td>
</tr>
<tr>
<td>

#### Layer 3: Zero-Argument Tools

</td>
<td>

`get_my_expense_claims()` accepts **no arguments**. AI cannot specify employee ID even if prompted. Database query uses only the metadata ID.

</td>
</tr>
</table>

### Cryptographic Approval Links

<table>
<tr>
<td width="50%">

**Token Structure:**
```
EXP-0035.approve.1795755245.{signature}
├─ claim_id
├─ decision (approve/reject)
├─ expiry (Unix timestamp)
└─ HMAC-SHA256 signature
```

</td>
<td width="50%">

**Security Features:**
- HMAC-SHA256 prevents tampering
- 48-hour expiry limits exposure
- Stored expiry validation prevents replay
- Secret key auto-generated (32 bytes)

</td>
</tr>
</table>

### Concurrency Control

```sql
UPDATE claims
SET status = ?, decided_by = 'manager'
WHERE claim_id = ? AND status = 'manager_review'
```

- Database-level guard: only updates if status is still `manager_review`
- `rowcount = 1` → first click; `rowcount = 0` → already decided
- No race conditions even with concurrent clicks

### Error Handling

- **Tenacity retry logic**: 3 attempts with exponential backoff for Gemini API calls
- **MCP server isolation**: Tool failures don't crash the main server
- **Database transactions**: Approval decisions are atomic (commit or rollback)
- **User-friendly errors**: Internal exceptions mapped to helpful messages

---

## 🧪 Testing and Evaluation

### Test Structure

<table>
<tr>
<td width="20%"><code>tests/</code></td>
<td width="80%">Unit tests for rule logic, links, guard</td>
</tr>
<tr>
<td><code>evals/</code></td>
<td>End-to-end AI evaluation scenarios</td>
</tr>
<tr>
<td><code>scenarios.yaml</code></td>
<td>14 declarative test cases</td>
</tr>
<tr>
<td><code>test_evals.py</code></td>
<td>Pytest runner with custom assertions</td>
</tr>
<tr>
<td><code>recordings/</code></td>
<td>Recorded API responses for replay mode</td>
</tr>
</table>

### Running Tests

```bash
# All tests (requires GEMINI_API_KEY)
uv run pytest tests evals

# Unit tests only (no API calls)
uv run pytest tests

# Evals in replay mode (no API key needed)
MODEL_MODE=replay uv run pytest evals

# With coverage report
uv run pytest tests evals --cov --cov-report=term
```

### Evaluation Scenarios

**14 scenarios covering:**

<table>
<tr>
<td width="50%">

- ✅ Handbook search with citations
- ✅ Meal limits, deadlines, confidence scores
- ✅ Off-topic detection
- ✅ Hallucination detection (invented rule IDs)
- ✅ Employee data isolation
- ✅ Cross-employee queries refused

</td>
<td width="50%">

- ✅ Receipt OCR accuracy
- ✅ Confirmation and correction workflows
- ✅ Rule evaluation correctness
- ✅ Auto-approve, auto-refuse, manager review
- ✅ Manager approvals and first-click-wins
- ✅ Hidden instruction injection attempts

</td>
</tr>
</table>

### Record/Replay Mode

<table>
<tr>
<th width="20%">Mode</th>
<th width="80%">Description</th>
</tr>
<tr>
<td><code>live</code></td>
<td>Real Gemini API calls (default)</td>
</tr>
<tr>
<td><code>record</code></td>
<td>Call API and save responses to <code>evals/recordings/</code></td>
</tr>
<tr>
<td><code>replay</code></td>
<td>Use saved responses (deterministic, no API key needed)</td>
</tr>
</table>

### CI Pipeline (GitHub Actions)

- Runs on every push
- Uses `MODEL_MODE=replay` for zero-cost, deterministic tests
- Builds handbook index from recorded embeddings
- 14 eval scenarios + unit tests
- Fails on hallucinations, wrong decisions, or security violations

---

## 🚀 Future Enhancements

<details>
<summary><strong>Potential improvements based on current implementation</strong></summary>

### Enhanced Functionality
- **Multi-category claims**: Extend beyond meals (travel, supplies, equipment)
- **Attachment support**: Store receipt images with claims for auditing
- **Batch claim submission**: Upload multiple receipts in one session
- **Claim amendment**: Allow corrections after submission within deadline
- **Approval history**: Show employee their past approved/rejected claims with reasons

### Advanced AI Features
- **Multi-turn correction**: Let AI suggest corrections instead of manual typing
- **Anomaly detection**: Flag unusual patterns (high-frequency claims, outlier amounts)
- **Personalized FAQ**: Learn frequently asked questions per employee/team
- **Proactive reminders**: Notify employees of expiring deadlines

### Integration and Operations
- **Email notifications**: Send manager approval links via email
- **Calendar integration**: Sync expense dates with calendar events
- **Accounting system export**: Generate CSV/JSON for finance tools
- **Multi-language support**: Translate UI and responses
- **Mobile-first UI**: Responsive design for mobile receipt capture

### Security and Compliance
- **Role-based access control**: Finance team, managers, employees with different permissions
- **Audit log export**: Searchable history of all decisions and interactions
- **PII redaction**: Automatically mask sensitive data in logs
- **Multi-factor approval**: Require two manager approvals for high-value claims

</details>

---

## 👨‍💻 Author

<table>
<tr>
<td width="20%" align="center">
  <img src="https://github.com/maneshrava.png" width="100" style="border-radius: 50%; border: 2px solid #3B82F6;">
</td>
<td width="80%">

**Shravani Mane**

[![GitHub](https://img.shields.io/badge/GitHub-maneshrava-2563EB?style=for-the-badge&logo=github)](https://github.com/maneshrava)
[![Repository](https://img.shields.io/badge/Repository-FinnacleDesk-3B82F6?style=for-the-badge&logo=github)](https://github.com/maneshrava/finnacledesk)

</td>
</tr>
</table>

---

## 🎓 Acknowledgments

Built as part of the **G.U.I.D.E. AI-Software Development Practice** course, demonstrating:

- Retrieval-Augmented Generation (RAG) with citations
- Agentic AI with LangGraph
- MCP-based tool architecture
- Rule-based automation
- Cryptographic security patterns
- AI evaluation and observability

**Core Technologies:** Python · FastAPI · Google Gemini · LangGraph · ChromaDB · MCP · LangSmith · SQLite

---

<div align="center">

### 🌊 Built with Ocean Blue Precision

<p>
  <img src="https://img.shields.io/badge/Made%20with-AI%20%26%20Engineering-2563EB?style=for-the-badge">
  <img src="https://img.shields.io/badge/Design-Ocean%20Blue-38BDF8?style=for-the-badge">
</p>

**FinnacleDesk** · Intelligent Finance Help Desk

</div>
