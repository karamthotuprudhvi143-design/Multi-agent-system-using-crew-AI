# Multi-Agent AI System using CrewAI | Self Project

A portfolio-ready Python application that decomposes a complex question into research, analysis, review, strategy, and a final executive report. It uses CrewAI for the live workflow, source-aware research tooling, Pydantic contracts, and a fully offline mock mode for repeatable demos and tests.

## Architecture

```mermaid
flowchart LR
    U[User query] --> R[Research Agent]
    R --> A[Data Analyst Agent]
    A --> V[Critical Reviewer Agent]
    V --> S[Decision / Strategy Agent]
    S --> W[Final Report Agent]
    W --> O[Structured response]
```

Each stage receives the relevant prior task outputs. The reviewer is deliberately placed before strategy so recommendations are based on checked evidence.

## Features

- Five YAML-configured, role-based CrewAI agents with deterministic sequential execution.
- Configurable search adapter: DuckDuckGo by default, Tavily when configured, and safe graceful fallbacks.
- Safe arithmetic/statistics utility (no unrestricted `eval`) and source-completeness validation.
- Pydantic models for research, analysis, review, strategy, and final-report contracts.
- Rich terminal interface, structured JSON report persistence, useful errors, and no secret logging.
- Offline `--mock` mode for a reproducible no-key demonstration; it explicitly does not claim live research.

## Tech stack

Python 3.11+, CrewAI, Pydantic, python-dotenv, Requests, PyYAML, Rich, Pandas, and pytest.

## Installation

```powershell
git clone <your-repository-url>
cd "multi agent system using crew ai"
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

If `py` is unavailable, install Python 3.11+ and ensure its launcher is added to PATH.

## Environment setup

For a live run, set these in `.env`:

```dotenv
LLM_API_KEY=your_provider_key
MODEL_NAME=gpt-4o-mini
SEARCH_PROVIDER=duckduckgo
# Optional for a compatible provider endpoint
LLM_BASE_URL=
# Required only when SEARCH_PROVIDER=tavily
SEARCH_API_KEY=
```

`duckduckgo` uses its public instant-answer endpoint and needs no key, though results can be sparse for specialised queries. Set `SEARCH_PROVIDER=tavily` for a dedicated search API.

## Usage

```powershell
python main.py --query "Compare edge and cloud deployment for a computer-vision product"
python main.py --demo
python main.py --demo --mock
python main.py --help
pytest -q
```

The live command requires `LLM_API_KEY`. The mock command exercises query validation, report persistence, Pydantic validation, and terminal rendering without LLM/search calls.

## Example offline output

```text
FINAL REPORT
Offline workflow completed for: Compare cloud deployment strategies
Confidence: LOW
Recommendation: Set LLM_API_KEY and run without --mock to obtain agent-generated, source-backed analysis.
```

## Project layout

```text
config/       Agent and task definitions
src/agents/   CrewAI agent factory
src/tasks/    Explicit sequential task hand-offs
src/tools/    Search, safe calculation, and source validation
src/models/   Pydantic schemas
src/utils/    Logging and domain errors
tests/        Unit and offline workflow tests
outputs/      Generated JSON reports (ignored by Git)
```

## Limitations

Live result quality depends on the configured LLM and retrieved sources. The default DuckDuckGo endpoint does not provide broad web indexing. Mock mode is intentionally only a plumbing demonstration, not an analytical substitute.

## Future improvements

- Parallel independent research agents
- Human-in-the-loop approval before final delivery
- Persistent memory, RAG, and vector-database retrieval
- Agent performance evaluation and trace storage
- Web UI and multi-model routing

## Suggested repository description

`A production-style CrewAI multi-agent workflow for source-aware research, analysis, fact-checking, strategy, and structured executive reporting.`

## Resume bullets

- Built a Python/CrewAI multi-agent system that sequences research, analysis, quality review, strategy, and executive-report agents through explicit task context.
- Implemented configurable web-search integration, safe calculation/statistics utilities, and source-completeness checks with graceful failure handling.
- Designed Pydantic-validated data contracts and persisted structured JSON reports to improve output reliability and downstream usability.
- Added Rich CLI observability, environment-based secret configuration, offline mock execution, and pytest coverage without paid API calls.
