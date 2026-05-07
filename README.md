# BizGraph AI

## AI Powered Unified Business Identifier and Activity Intelligence System

BizGraph AI is an explainable AI powered intelligence layer designed to solve the fragmented business identity problem across government department systems.

The platform enables cross department business entity resolution, Unified Business Identifier (UBID) generation, business activity intelligence, and operational analytics without modifying existing government infrastructure.

Built for the AI for Bharat Hackathon 2026 under the Karnataka Commerce & Industry theme.

---

# Problem Statement

Government department systems operate independently with different schemas, identifiers, and data formats.

The same business may exist across multiple systems with:
- inconsistent names
- incomplete PAN or GSTIN information
- varying address formats
- duplicate records
- fragmented activity data

As a result:
- businesses cannot be reliably linked
- operational intelligence becomes difficult
- activity tracking remains fragmented
- government analytics are limited

BizGraph AI addresses this by creating a unified and explainable intelligence layer on top of existing systems.

---

# Key Features

## Unified Business Identifier (UBID)
Generates a unified identifier for businesses across fragmented department systems.

## Explainable Entity Resolution
Matches records using:
- GSTIN
- PAN
- Business Name Similarity
- Address Similarity

Every linkage decision includes transparent evidence and confidence scoring.

## Human Review Workflow
Ambiguous matches are routed to reviewers instead of being merged automatically.

## Activity Intelligence
Infers business operational status:
- Active
- Dormant
- Closed

Based on:
- inspections
- renewals
- compliance events
- operational signals

## Unified Business Profile
Creates a consolidated business view across multiple department systems.

## Operational Query Engine
Enables advanced government intelligence queries on unified business data.

## Non Intrusive Architecture
Works alongside existing systems without migration or schema modification.

---

# System Workflow

```text
Department Systems
(Shops, Labour, Factories, KSPCB)

        ↓

Data Ingestion Layer

        ↓

Entity Resolution Engine

        ↓

Confidence Scoring

        ↓

Auto Approval OR Human Review

        ↓

UBID Generation

        ↓

Activity Intelligence Engine

        ↓

Government Analytics Dashboard
```

---

# Technology Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | Python |
| Data Processing | Pandas |
| Matching Engine | RapidFuzz |
| Visualization | Plotly |

---

# Project Structure

```text
bizgraph-ai/
│
├── app.py
├── requirements.txt
│
├── data/
│   ├── department_data.csv
│   └── activity_data.csv
│
├── utils/
│   ├── __init__.py
│   ├── matcher.py
│   ├── ubid.py
│   └── activity.py
│
└── reviewer/
    ├── __init__.py
    └── review_log.csv
```

---

# Installation

## Clone Repository

```bash
git clone <repository-url>
cd bizgraph-ai
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Application

```bash
streamlit run app.py
```

---

# Example Capabilities

## Entity Resolution

```text
ABC Traders
ABC Traders Pvt Ltd
```

### Evidence
- GSTIN Exact Match
- PAN Exact Match
- Name Similarity
- Address Similarity

### Decision
Auto Approved

---

## Human Review Workflow

```text
Delta Industries
Delta Indstries
```

### Decision
Needs Review

Reviewer validation required before linkage commitment.

---

# Government Intelligence Queries

Example operational queries:
- Active businesses in pincode 560058
- Dormant factories with no recent inspections
- Businesses linked across multiple departments
- High risk compliance entities

---

# Compliance With Hackathon Constraints

BizGraph AI strictly follows all stated constraints:

- No source department systems modified
- Supports synthetic and scrambled datasets
- Explainable and reversible decisions
- Human review for ambiguous matches
- No hosted LLM processing on sensitive raw data

---

# Future Scope

- Real time department API integrations
- ML based confidence calibration
- Graph based entity resolution
- Reviewer feedback learning loop
- Event driven operational intelligence
- Cross department analytics engine

---

# Vision

BizGraph AI aims to provide Karnataka Government with a scalable, explainable, and operationally realistic unified business intelligence platform without requiring disruptive system migration.

---

# Team

AI for Bharat Hackathon 2026 Submission

Team Name: StrikeForce

---