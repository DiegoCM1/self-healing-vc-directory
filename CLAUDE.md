# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Purpose

A self-healing VC portfolio directory. It monitors portfolio companies for changes across the web, runs them through a three-tier AI pipeline to determine significance, and surfaces diffs to a human reviewer who accepts or rejects updates with a single click.
I am preparing for a technical deep dive for a Senior AI Engineer role at 500 Global. My task is to build a Venture Intelligence Engine. Based on their job description, they want someone to own 'enrichment/extraction/normalization pipelines' , build 'tool-using agents' , and detect 'hallucinations, data drift, and model degradation'. They also need me to 'Optimize for quality, cost, latency, and reliability' and 'translate complex data into simple insights'. Your task is to help me polish my design decisions, scalability and quality arguments, and code structure to perfectly align with these requirements.

## Tech Stack

- **Backend:** FastAPI + Python (inside `backend/`)
- **Agent Orchestration:** LangGraph (three-tier pipeline)
- **Data Validation:** Pydantic v2
- **Frontend:** TBD
- **Database:** TBD

## Running the Backend

```bash
cd backend
source ../venv/bin/activate
uvicorn app.main:app --reload
```

## Three-Tier Agent Pipeline (Core Architecture)

The intelligence of this system lives in a LangGraph `StateGraph`. Each tier is a node; routing between them is done via conditional edges.

```
Tier 1 (Detect) → Tier 2 (Judge) → Tier 3 (Investigate) → Human-in-the-Loop
```

- **Tier 1:** Lightweight change detector. Watches company websites, founder LinkedIn profiles, and any public signal for *any* diff. Acts as a gatekeeper — cheapest possible operation.
- **Tier 2:** Cheap/fast AI judge. Reads the Tier 1 diff and decides: is this noise or does it warrant deep investigation? Routes to Tier 3 or terminates.
- **Tier 3:** Powerful AI agent. Full web scrape + synthesis. Produces a structured diff against the existing `CompanyGoldenRecord`. Expensive — only triggered by Tier 2 or the 30-day fallback rule.
- **30-day rule:** Any company without a triggered review in 30 days auto-triggers Tier 3.

## Core Data Model

The central record is `CompanyGoldenRecord` (Pydantic v2). Key sub-models:

- `Founder` — name, role, contact_info, linkedin_url
- `FinancialSignals` — hiring_velocity (Enum), active_job_openings, funding_rumors, signal_summary
- `CommercialMomentum` — new_markets_entered, key_partnerships, new_products_launched
- `Source` — url, description
- Enums: `StageEnum` (Pre-Seed → Growth → Unknown), `VelocityEnum` (Slow / Stable / Aggressive)

The LangGraph state wraps this record and carries the diff, tier decisions, and provenance through the pipeline.

  - 500 Global site https://500.co/portfolio = one-time seed to bootstrap the record
  - Tier 3 agent = the ongoing source of truth from that point forward
  - CompanyGoldenRecord = current best-known state, regardless of which source last updated it

## Human-in-the-Loop

After Tier 3 runs, the pipeline checkpoints and waits. FastAPI exposes an endpoint the frontend calls when a human accepts or rejects the proposed update. On accept, the `CompanyGoldenRecord` is patched with the new data.