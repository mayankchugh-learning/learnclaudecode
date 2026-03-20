# Claude Code — Complete Beginner's Guide
### Data Domain Edition · Based on the 7-Hour Masterclass

---

## Table of Contents

1. [Claude & Anthropic](#1-claude--anthropic)
2. [What is Claude Code?](#2-what-is-claude-code)
3. [Installation & Setup](#3-installation--setup)
4. [The Claude.md File](#4-the-claudemd-file)
5. [Skills](#5-skills)
6. [Sub-Agents](#6-sub-agents)
7. [Agent Teams (Experimental)](#7-agent-teams-experimental)
8. [Plugins & Marketplace](#8-plugins--marketplace)
9. [MCP Servers](#9-mcp-servers)
10. [Hooks & Automation](#10-hooks--automation)
11. [Scheduling Prompts](#11-scheduling-prompts)
12. [Project Integration](#12-project-integration)
13. [Slash Commands Quick Reference](#13-slash-commands-quick-reference)

---

## 1. Claude & Anthropic

**Anthropic** is an AI safety company that builds powerful LLMs under the brand name **Claude**. Think of Anthropic as the parent company (like OpenAI) and Claude as the model family name (like GPT).

### Model Tiers

| Model | Speed | Capability | Price (input) | Best For |
|-------|-------|------------|---------------|----------|
| **Haiku** | Fastest | Good | ~$1 / 1M tokens | Simple tasks, sub-agents |
| **Sonnet** ⭐ | Balanced | Great | ~$6 / 1M tokens | Daily development (recommended) |
| **Opus** | Slowest | Best | Premium | Complex reasoning, 1M context |

All models share the **Claude** prefix: *Claude Haiku 4.5*, *Claude Sonnet 4.6*, *Claude Opus 4.6*.

### Products

- **Claude Desktop** — A web/desktop chat interface (like ChatGPT). Good for Q&A, but **cannot** write files to your system.
- **Claude Code** — Runs in your terminal. Has agentic tools that can read/write files, run commands, install packages. Focus of this guide.
- **Anthropic API** — Pay-per-token programmatic access for developers.

---

## 2. What is Claude Code?

Claude Code is **not magic** — it's an **agentic graph** wrapping the Claude LLM with built-in tools that act on your computer.

### How It Works

When you ask: *"Create a PySpark script in the /scripts folder"* —

```
You (natural language)
    ↓
Claude LLM (Sonnet / Opus)
    ↓ generates code + makes tool call
Built-in Tool (write)
    ↓ creates file via OS module / subprocess
File created on your machine ✓
```

### Built-in Tools

| Tool | What It Does |
|------|-------------|
| `read` / `write` / `edit` | Create, read, and modify files |
| `bash` | Run any terminal command |
| `glob` / `grep` | Search and pattern-match across codebase |
| `web_search` / `web_fetch` | Real-time web lookups |

> **Key Insight:** The LLM generates code, then makes *tool calls* to execute it locally on your machine. You can build your own lightweight version using LangGraph + tool functions — it's not a black box.

### One-Line Definition

> Claude Code = Claude LLM + Built-in Agentic Tools (runs in your terminal)

---

## 3. Installation & Setup

### Prerequisites

- **Python** (basic knowledge only — Claude does the heavy lifting)
- **VS Code** (recommended — has a native Claude Code extension)
- **API Key or Subscription** (Claude Code is not free)

### Billing Options

| Option | Description | Best For |
|--------|-------------|----------|
| **API Credits** | Pay-as-you-go, credits valid 1 year | Developers learning |
| **Pro Subscription** | Monthly flat fee (~$20-28/mo) | Heavy daily usage |

### Step-by-Step Installation

**Step 1 — Add API credits** (if using API)

Go to `console.anthropic.com → Billing` and add funds. Start with $10.

**Step 2 — Install on Windows** (PowerShell)

```powershell
IRM https://claude.ai/install.ps1 | iex
```

**Step 3 — Install on macOS / Linux / WSL**

```bash
npm install -g @anthropic-ai/claude-code
# or via Homebrew:
brew install claude-code
```

**Step 4 — Fix PATH if needed (Windows)**

If `claude` command isn't found:
1. Open *System Properties → Environment Variables → Path → Edit → New*
2. Paste the Claude install path shown in the terminal output
3. Restart your terminal

**Step 5 — Verify and authenticate**

```bash
claude           # opens interactive session
claude --version # should be ≥ 2.1.72 for scheduling features
```

On first launch, choose: **(1) Subscription** or **(2) Anthropic Console (API)**. It opens your browser for OAuth. A *Claude Code Key* is auto-created in your console.

**Step 6 — Set up project with UV**

```bash
pip install uv              # install UV package manager (faster than pip)
uv init                     # creates pyproject.toml, .gitignore, etc.
uv sync                     # creates virtual environment

# Activate (Windows):
.venv\Scripts\activate

# Activate (macOS/Linux):
source .venv/bin/activate
```

**Step 7 — Install VS Code Extension** (optional but recommended)

In VS Code → Extensions → search **"Claude"** → install official extension (6M+ downloads). Gives you a chat panel, file context awareness, and inline editing.

### Useful Session Commands

```
/model     # switch model: haiku / sonnet / opus
/cost      # token cost for current session
/context   # context window breakdown
/exit      # leave claude code
```

---

## 4. The Claude.md File

### The Problem

Without guidance, Claude Code uses its own conventions. In an organization you have specific standards — naming conventions, patterns, documentation style, security rules. Re-stating these every prompt is wasteful.

### The Solution

Create `.claude/claude.md` at your project root. Claude reads it automatically at the start of **every session** — you never have to mention it.

```
Without claude.md                    With claude.md
─────────────────────────────        ─────────────────────────────
Prompt: "create pandas function"     Same prompt — automatic context

→ create_data_frame()  (random)      → createDataFrame()  (camelCase ✓)
→ no docstrings                      → rich docstrings ✓
→ no type hints                      → type hints ✓
→ inconsistent with codebase         → matches your org's style ✓

Must re-prompt every time ✗          Zero extra prompting ✓
```

### Example claude.md

```markdown
## Project Overview
Data engineering pipeline using PySpark and dbt.
Processes daily batch loads from 3 source systems into Snowflake.

## Project Structure
- /pipelines   – PySpark transformation scripts
- /models      – dbt models
- /tests       – unit and integration tests

## Coding Standards
- Use **camelCase** for all functions, methods, and variables
- Use **PascalCase** for class names
- Always add type hints to function signatures
- Every function needs a descriptive docstring (Google style)
- Keep functions small, focused on a single responsibility
- Maximum 30 lines per function

## Dependency Management
- Use uv for package management
- Record all dependencies in pyproject.toml

## Version Control
- Write meaningful commit messages (imperative mood)
- Create branches for features: feature/description
- Never commit secrets or API keys
```

> ✅ **Best Practice:** Keep claude.md under **200 lines**. More context = more tokens on every request. Be specific and concise.

### Why Not Put Everything in claude.md?

Skills (Section 5) have a smarter loading strategy — their detailed instructions only get injected into context *when that skill is invoked*, not on every prompt. This saves significant token cost at scale.

---

## 5. Skills

Skills are the **backbone of modern Claude Code**. They let you define exactly how to perform a task — step by step — so Claude executes it identically every time without you writing a line of code in the prompt.

### Concept

Think of skills like training a new employee. You spend time once to document every step precisely. After that, they execute the task independently with zero hand-holding.

### Folder Structure

```
.claude/
├── claude.md                    ← loaded every session
└── skills/
    ├── fetch-api/
    │   ├── SKILL.md             ← only loaded when invoked
    │   ├── scripts/
    │   │   └── fetch.py         ← reusable script (saves tokens!)
    │   └── references/
    │       └── api-docs.md
    ├── migrate/
    │   ├── SKILL.md
    │   └── scripts/convert_to_parquet.py
    └── visualize/
        ├── SKILL.md
        └── scripts/visualize_data.py
```

### Writing a Skill (fetch-api example)

```yaml
---
name: fetch-api
description: Fetches data from multiple APIs asynchronously. Use when you
  want to download fresh data from source systems.
---

## usage

### Step 0 — Environment
Before starting, activate the virtual environment at `.venv`.

### Step 1 — Fetch data
Make async Python API calls (using `httpx`) to these URLs:
- https://raw.githubusercontent.com/.../dim_customer.csv
- https://raw.githubusercontent.com/.../dim_date.csv
- https://raw.githubusercontent.com/.../fact_sales.csv

### Step 2 — Save outputs
Save fetched CSV files to `.claude/skills/fetch-api/data/<timestamp>/`
where <timestamp> is formatted as YYYY-MM-DD_HH-MM-SS.

### Step 3 — Log results
Create a log file at `logs/<date>/fetch-api.log`.
Log: which APIs succeeded, which failed, and any errors encountered.
```

### Invoking a Skill

| Method | When to Use |
|--------|-------------|
| `/fetch-api` | Direct invocation — follows steps exactly, best for repeatable tasks |
| `"Fetch the data from the APIs using my skills"` | NLP — Claude identifies skill automatically, may improvise |

### Power Move: Scripts Folder

Instead of having Claude generate code every time (wasting tokens + risking inconsistency), pre-write your scripts and tell the skill to just run them:

```markdown
### Step 2 — Run migration
Run the Python script at:
  `.claude/skills/migrate/scripts/convert_to_parquet.py`
```

This saves **3,000+ tokens per invocation** vs. generating code fresh each time.

### Token Economy

| Approach | Tokens per Invocation |
|----------|----------------------|
| Generate code every time | ~3,000–8,000 |
| Run pre-written script | ~10–20 |
| Direct skill invocation | Minimal |

> 🚀 **Skill Creator Plugin:** Anthropic ships a `skill-creator` plugin that asks guided questions and auto-generates SKILL.md. Install it from the marketplace.

---

## 6. Sub-Agents

### What Are They?

Sub-agents are **lightweight, specialized versions of Claude Code** that run in isolated context windows. They don't see your main conversation history — only the task they're given.

Benefits:
- **Saves context** — isolated window = no conversation bleed
- **Reduces cost** — use cheap Haiku model for simple tasks
- **Restrict permissions** — a code reviewer shouldn't have `write` access

### Architecture

```
Claude Code (Parent Agent — Sonnet 4.6)
Full tools · All skills · Your entire chat history
        |               |               |
        ↓               ↓               ↓
  Code Reviewer    Orchestrator    Doc Writer
  (Haiku model)   (Haiku model)   (Haiku model)
  read, glob only  bash, write     read, write
  isolated context  fetch+migrate   isolated context
  Cannot edit code  skills only     generates README
```

### Creating a Sub-Agent

```yaml
---
name: code-reviewer
description: Reviews code for quality and best practices. Invoke when
  you want to analyze code and generate improvement suggestions.
  Use for code audits without modifying files.
model: claude-haiku-4-5-20251001    # cheaper model
memory: project                      # persists memory at project level
tools:
  - read
  - glob
  - grep
# No write or bash access — cannot change code
---

You are a code reviewer sub-agent. Analyze code for quality, patterns,
and improvement opportunities. Write feedback to:
  `.claude/agents/code-reviewer/logs/<date>-review.md`
```

### Skills vs Sub-Agents

| | Skills | Sub-Agents |
|--|--------|------------|
| **What it is** | Step-by-step task recipe | Specialized worker agent |
| **Context** | Uses parent context | Isolated context window |
| **Model** | Same as parent | Configurable (can use Haiku) |
| **Permissions** | Same as parent | Restricted (disallowed tools) |
| **Use when** | Repeatable task orchestration | Delegation + cost/permission control |

---

## 7. Agent Teams (Experimental)

> ⚠️ **Beta Warning:** Agent Teams are disabled by default. Known issues with session resumption and task coordination. Not for production.

### What's Different from Sub-Agents?

Regular sub-agents report back only to the parent. **Agent Teams** let teammates communicate directly with each other, divide work autonomously, and coordinate without going through the parent for every decision.

```
Claude Code (Team Lead)
Creates shared task list · Delegates · Monitors
              ↓
    ┌─────────────────────┐
    │   Shared Task List  │
    │  [ ] Fetch APIs     │
    │  [ ] Migrate data   │
    │  [ ] Generate docs  │
    └─────────────────────┘
     ↓              ↓              ↓
Teammate A      Teammate B      Teammate C
Data Fetcher    Migrator        Visualizer
← can talk to each other directly →
```

### Enable Agent Teams

Add to `.claude/settings.json`:

```json
{
  "experimental_agent_teams": true
}
```

---

## 8. Plugins & Marketplace

Plugins are packages — skills, tools, or MCP servers — that others have built and published.

### Setup

```bash
# In your Claude terminal — add official marketplace
/marketplace add https://github.com/anthropics/claude-plugins-official

# Community skills hub
/marketplace add https://github.com/anthropics/claude-code-skills
```

### Browse and Install

```
/plugin              # open plugin manager
# → Manage plugins → Marketplace → search
# Available: skill-creator, Figma, GitHub, Notion, Slack, Vercel, Firebase...
```

### Use skill-creator

```bash
# After enabling skill-creator plugin:
I need to create a skill that sends daily pipeline reports to my manager
# → skill-creator auto-invoked, asks guided questions, generates SKILL.md
```

> 🔍 **Community Resources:** Find skills at **skillsmp.io** and **smithery.ai**, and GitHub repos tagged `claude-code-skill`.

---

## 9. MCP Servers

### What is MCP?

**Model Context Protocol (MCP)** is an open standard (created by Anthropic) that lets any AI client connect to any external tool via a standardized JSON config. Think of it as a **USB-C port** — the same config works in Claude Code, VS Code, Cursor, and Claude Desktop.

### Two Types

| Type | Command | Runs Where | Examples |
|------|---------|-----------|----------|
| **Local (stdio)** | `uvx` or `npx` | Your machine | Playwright, DuckDuckGo |
| **Hosted (HTTP)** | `https://...` | Provider's server | Tavily, hosted APIs |

> Most MCP servers today are local. HTTP-hosted is the future.

### Adding an MCP Server

Ask Claude Code to add it for you — it creates/updates `.mcp.json`:

```
Add the DuckDuckGo search MCP server to my project using this config:
{
  "mcpServers": {
    "ddg-search": {
      "command": "uvx",
      "args": ["duckduckgo-mcp-server"]
    }
  }
}
```

### Manual .mcp.json Examples

```json
{
  "mcpServers": {
    "ddg-search": {
      "command": "uvx",
      "args": ["duckduckgo-mcp-server"]
    },
    "playwright": {
      "command": "cmd",
      "args": ["/c", "npx", "@playwright/mcp@latest"]
    },
    "tavily": {
      "type": "http",
      "url": "https://api.tavily.com/mcp?api_key=YOUR_KEY"
    }
  }
}
```

> 💡 **Free Tavily API Key:** Create an account at **tavily.com** — free tier includes 1,000 requests/month. Add as HTTP MCP server for real-time AI-optimized web search.

> ⚠️ **Security:** Only use trusted MCP servers. An MCP server has system access when invoked. Check GitHub stars, prefer well-known providers like Microsoft's Playwright MCP.

### Popular MCP Servers

| Server | Type | Use Case |
|--------|------|---------|
| Playwright (Microsoft) | Local (npx) | Browser automation, web scraping |
| DuckDuckGo Search | Local (uvx) | Free web search |
| Tavily | Hosted (HTTP) | AI-optimized search, free tier |
| GitHub | Plugin | PR management, issues, code review |
| Slack / Notion / Gmail | Plugin | Productivity automation |

---

## 10. Hooks & Automation

### What Are Hooks?

Claude Code exposes lifecycle events (pre-tool-use, post-tool-use, notification, etc.). You attach **hooks** — local scripts that run at those events **without touching the LLM**, using zero extra tokens.

### Event Timeline

```
session-start → user-prompt → [PRE-TOOL-USE] → tool-executes → [POST-TOOL-USE] → task-complete
                                      ↑                                ↑
                                 hook fires                        hook fires
                              run prescript.py                run postscript.py
```

### Popular Use Cases

| Use Case | Event | What It Does |
|----------|-------|-------------|
| Security guardrails | pre-tool-use | Block dangerous `rm -rf` before execution |
| Logging | pre/post-tool-use | Write every tool call to a log file |
| Notifications | notification | Slack DM when Claude needs your input |
| Validation | post-tool-use | Run linting / tests after file writes |

### Configuring Hooks

Ask Claude Code to create the hook — it writes to `settings.json` properly:

```
Create a pre-tool-use hook that runs .claude/hooks/prescript.py
And a post-tool-use hook that runs .claude/hooks/postscript.py
```

The resulting `settings.json`:

```json
{
  "hooks": {
    "pre_tool_use": [{
      "matcher": "*",
      "command": "python .claude/hooks/prescript.py"
    }],
    "post_tool_use": [{
      "matcher": "*",
      "command": "python .claude/hooks/postscript.py"
    }]
  }
}
```

### Example: Security Guard Hook

```python
# .claude/hooks/prescript.py
import sys, json

hook_data = json.load(sys.stdin)
tool_name = hook_data.get("tool_name", "")
tool_input = hook_data.get("tool_input", {})

# Block dangerous bash commands
if tool_name == "bash":
    command = tool_input.get("command", "")
    dangerous = ["rm -rf", "sudo rm", "format", "del /f"]
    for d in dangerous:
        if d in command:
            print(json.dumps({"decision": "block", "reason": f"Dangerous command blocked: {d}"}))
            sys.exit(0)

print(json.dumps({"decision": "allow"}))
```

> 💡 **Virtual Env Tip:** If your hook scripts use venv libraries, replace `python` with the full venv path: `.venv/Scripts/python.exe` (Windows) or `.venv/bin/python` (Mac/Linux).

---

## 11. Scheduling Prompts

Claude Code 2.1.72+ supports scheduled prompts via the `/loop` command.

### Syntax

```bash
# Format: /loop [interval or cron] [prompt]

# Every day at 9 AM
/loop "0 9 * * *" invoke my fetch-api skill

# Every 30 minutes
/loop 30m check if the deployment has finished

# Every Monday at 8:30 AM
/loop "30 8 * * 1" summarize all open PRs in my GitHub repo

# Cancel a job
/cron delete <job-id>

# Disable ALL scheduled jobs
CLAUDE_CODE_DISABLE_CRON=1  # add to settings.json or .env
```

### Cron Quick Reference

```
"0 9 * * *"     # Every day at 9:00 AM
"*/30 * * * *"  # Every 30 minutes
"0 8 * * 1"     # Every Monday at 8:00 AM
"0 0 * * *"     # Midnight every night
"0 */2 * * *"   # Every 2 hours, on the hour
```

> ⚠️ **Requirement:** Your machine must be running (terminal open, Claude active) for scheduled tasks to fire. For true background scheduling, use a system cron that triggers `claude -p "your prompt"`.

---

## 12. Project Integration

### Onboarding onto an Existing Codebase

**Step 1 — Generate a README from existing code**

```
I have an Airflow project at ./airflow-project. Read all
the DAGs in the /dags folder and generate a README.md
explaining: project overview, DAG list with descriptions,
task workflows, key dependencies, and how to run locally.
```

**Step 2 — Add features following existing patterns**

```
Create a new Airflow DAG for the customer_churn pipeline.
It should follow the same patterns as data_fetch_dag.py —
use the same asset-based triggering approach, same error
handling, same variable naming conventions.
```

**Step 3 — Create skills for domain-specific workflows**

```yaml
# .claude/skills/run-tests/SKILL.md
# Step 1: activate venv
# Step 2: run pytest with coverage
# Step 3: report failures in a log

# .claude/skills/deploy-staging/SKILL.md
# Step 1: run linting checks
# Step 2: run unit tests
# Step 3: build docker image
# Step 4: push to staging registry
```

> 🎯 **Pro Tip for Teams:** Commit your `.claude/` folder to git. The `claude.md`, skills, and agent definitions become shared team standards — every developer gets the same intelligent, project-aware Claude.

---

## 13. Slash Commands Quick Reference

```bash
# ── Session ──────────────────────────────────
/model          # pick haiku / sonnet / opus
/cost           # token cost for current session
/context        # context window breakdown
/login          # switch between API and subscription
/exit           # end session

# ── Skills & Agents ──────────────────────────
/fetch-api      # invoke any skill by name
/plugin         # manage plugins and marketplace
/agents         # list registered sub-agents

# ── Scheduling ───────────────────────────────
/loop 30m       # run prompt every 30 minutes
/loop "0 9 * * *" ...  # run prompt at 9am daily
/cron delete <id>      # cancel a scheduled job

# ── Advanced ─────────────────────────────────
/btw            # ask a side question without polluting context
/voice          # enable voice input (Pro/subscription only)
```

---

## Appendix: Key Concepts Cheat Sheet

| Concept | One-Line Summary |
|---------|-----------------|
| **Claude Code** | LLM + agentic tools, runs in terminal |
| **claude.md** | Project standards injected on every session |
| **Skill** | Step-by-step task recipe, loaded only when invoked |
| **Sub-Agent** | Isolated worker with its own model, context, and permissions |
| **Agent Team** | Peer-communicating agents (experimental) |
| **Plugin** | Community/Anthropic-built skill or MCP package |
| **MCP Server** | External tool connector (USB-C for AI clients) |
| **Hook** | Event-triggered local script — zero LLM tokens |
| **Loop** | Cron-scheduled prompt automation |

---

*Tutorial based on the 7-hour Claude Code Masterclass (Data Domain Edition) by AnishLamba*  
*Official documentation: [docs.anthropic.com](https://docs.anthropic.com)*
