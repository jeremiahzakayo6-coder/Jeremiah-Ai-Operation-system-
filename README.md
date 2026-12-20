# Jeremiah-AI-Operation-System (JAOS)

**Enterprise Multi-Agent AI Operating System for business automation, finance, customer management, and intelligent workflows.**

![Status](https://img.shields.io/badge/status-early%20development-orange)
![License](https://img.shields.io/badge/license-MIT-blue)
![Architecture](https://img.shields.io/badge/architecture-multi--agent-informational)

---

## Table of Contents

- [Overview](#overview)
- [Problem Statement](#problem-statement)
- [Key Objectives](#key-objectives)
- [Core Modules](#core-modules)
- [System Architecture](#system-architecture)
- [Use Cases](#use-cases)
- [Getting Started](#getting-started)
- [Roadmap](#roadmap)
- [Design Principles](#design-principles)
- [Contributing](#contributing)
- [Security](#security)
- [License](#license)
- [Author](#author)

---

## Overview

**JAOS** is a multi-agent AI operating system built to streamline business operations. Rather than relying on a single general-purpose assistant, JAOS coordinates multiple specialised AI agents. Each agent owns a specific business domain, and a central orchestrator plans tasks and routes work between them.

> **Project status:** JAOS is in early development. The orchestrator, Finance Agent and Customer Agent work in two modes: rule-based (default) and LLM-powered when an Anthropic API key is configured.
> ✅ = completed  |  🔲 = planned

## Problem Statement

Small and medium-sized businesses spend a significant share of their time on repetitive operational work: reconciling finances, responding to customers, tracking follow-ups, and moving data between disconnected tools. This work is costly, error-prone, and difficult to scale.

## Key Objectives

- **Automate** repetitive operational tasks across departments
- **Coordinate** specialised AI agents on complex, multi-step workflows
- **Inform** decision-making with clear, AI-assisted financial and customer insights
- **Integrate** with the tools businesses already use
- **Preserve human oversight** for high-impact decisions

## Core Modules

| Module | Description | Status |
|---|---|---|
| **Orchestrator** | Receives requests, plans tasks, and delegates them to the appropriate agent | ✅ MVP |
| **Finance Agent** | Expense tracking, invoicing support, financial summaries and reporting | ✅ MVP |
| **Customer Agent** | Customer inquiries, follow-ups, and relationship records | ✅ MVP |
| **Workflow Agent** | Multi-step business workflows and scheduled automations | 🔲 Planned |
| **Memory & Knowledge Layer** | Shared business context accessible to all agents | 🔲 Planned |
| **Integrations Layer** | Connectors for email, spreadsheets, messaging, payments, and data APIs | 🔲 Planned |

## System Architecture

```
            ┌───────────────────────┐
            │   User / Business     │
            └───────────┬───────────┘
                        │
              ┌─────────▼─────────┐
              │   Orchestrator    │
              └──┬──────┬──────┬──┘
                 │      │      │
        ┌────────▼┐  ┌──▼─────┐ ┌▼────────────┐
        │ Finance │  │Customer│ │  Workflow   │
        │  Agent  │  │ Agent  │ │   Agent     │
        └────┬────┘  └───┬────┘ └──────┬──────┘
             │           │             │
        ┌────▼───────────▼─────────────▼────┐
        │   Shared Memory + Integrations    │
        └───────────────────────────────────┘
```

**How it works:**
1. A user or system submits a request to the Orchestrator.
2. The Orchestrator breaks the request into tasks and assigns each to the right agent.
3. Agents use shared memory and integrations to complete their tasks.
4. Results are combined and returned, with human approval where required.

## Use Cases

- **Finance:** Summarise monthly expenses and generate financial reports
- **Customer management:** Draft replies to inquiries and schedule follow-ups
- **Operations:** Automate recurring workflows such as reminders, reporting, and data entry
- **Decision support:** Turn business data into clear, actionable summaries

## Getting Started

**Requirements:** Python 3.10 or newer. The `anthropic` package is optional and only needed for LLM mode.

```bash
# Clone the repository
git clone https://github.com/jeremiahzakayo6-coder/Jeremiah-Ai-Operation-system-.git
cd Jeremiah-Ai-Operation-system-

# Run the demo in rule-based mode (no setup needed)
python main.py
```

The demo routes three sample requests through the orchestrator: an expense summary (Finance Agent), a customer reply draft (Customer Agent), and an unsupported request that no agent can handle.

### LLM mode (optional)

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY="your-key-here"
python main.py
```

With a key configured, the orchestrator routes requests by meaning, the Finance Agent adds insights, and the Customer Agent drafts replies. If the key or package is missing, or an API call fails, JAOS automatically falls back to rule-based mode. Finance totals are always computed in code, and customer replies always require human approval.

## Roadmap

- [x] Define project vision and scope
- [x] Set up project structure and configuration
- [x] Build the Orchestrator (keyword-based routing)
- [x] Implement Finance Agent (MVP)
- [x] Implement Customer Agent (MVP)
- [x] Connect agents to an LLM (Anthropic API, with rule-based fallback)
- [ ] Add workflow automation and scheduling
- [ ] Add integrations (email, spreadsheets, messaging)
- [ ] Write documentation and usage examples
- [ ] Publish first tagged release (v0.1.0)

## Design Principles

- **Modularity:** each agent is independent and replaceable
- **Transparency:** agent actions are logged and traceable
- **Human-in-the-loop:** sensitive actions require approval
- **Security first:** credentials and customer data are handled safely
- **Extensibility:** new agents and integrations can be added easily

## Contributing

Contributions, ideas, and feedback are welcome.

1. Open an **Issue** to discuss a bug or feature idea
2. Fork the repository and create a feature branch
3. Submit a **Pull Request** with a clear description of your changes

## Security

Never commit API keys, passwords, or customer data to this repository. Use environment variables or a secrets manager for credentials. To report a vulnerability, please open a private security advisory on GitHub.

## License

This project is licensed under the [MIT License](LICENSE).

## Author

**Jeremiah Zakayo**  
GitHub: [@jeremiahzakayo6-coder](https://github.com/jeremiahzakayo6-coder)
