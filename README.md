# Financial Intelligence Platform (FIP)

> Transform financial reports into structured, governed and analytics-ready data.

![Python](https://img.shields.io/badge/Python-3.12+-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16+-blue)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.x-red)
![Poetry](https://img.shields.io/badge/Poetry-enabled-blueviolet)
![License](https://img.shields.io/badge/license-MIT-green)

---

# Overview

Financial Intelligence Platform (FIP) is an enterprise-grade platform for transforming financial reports into a governed analytical model.

The platform ingests financial documents from multiple sources, extracts structured data, normalizes accounting information, builds a canonical financial model and publishes an analytical semantic layer ready for dashboards and business intelligence.

---

# Architecture

```
Financial Report
(PDF / Excel / CSV / API / XBRL)

        │

        ▼

Financial Parsing Engine

        │

        ▼

Canonical Financial Model

        │

        ▼

Normalization Engine

        │

        ▼

Business Rules Engine

        │

        ▼

Validation Engine

        │

        ▼

Data Warehouse

        │

        ▼

Business Semantic Layer

        │

        ▼

Executive Dashboard
```

---

# Main Components

## Financial Parsing Engine (FPE)

Responsible for document ingestion and parsing.

Supported sources:

- PDF
- Excel
- CSV
- APIs
- XBRL (Roadmap)

---

## Canonical Financial Model (CFM)

Enterprise canonical representation of financial events.

Main entities:

- FinancialDocument
- FinancialSection
- FinancialTable
- FinancialRow
- FinancialCell
- FinancialEvent

---

## Data Warehouse

Star Schema composed of:

Dimensions

- dim_empresa
- dim_tempo
- dim_segmento
- dim_conta_dre

Facts

- fato_financeira
- fato_volume

---

## Business Semantic Layer

Analytical views:

- vw_dre
- vw_receita
- vw_volume
- vw_segmentos
- vw_margens
- vw_resumo_executivo

---

## Executive Dashboard

Business Cockpit composed of:

- Executive Overview
- DRE
- Revenue
- Operations
- Profitability
- Segments
- Financial Analysis

---

# Project Structure

```
financial-intelligence-platform/

├── app/
├── domain/
├── application/
├── infrastructure/
├── parser/
├── normalization/
├── business_rules/
├── validator/
├── warehouse/
├── analytics/
├── dashboard/
├── docs/
├── tests/
├── docker/
└── .github/
```

---

# Technology Stack

- Python 3.12+
- PostgreSQL
- SQLAlchemy
- Pydantic
- Poetry
- Docker
- Ruff
- MyPy
- Pytest
- GitHub Actions
- MkDocs

---

# Development Roadmap

## Release 1.0

- Foundation
- Financial Parsing Engine
- Canonical Financial Model
- Data Warehouse
- Business Semantic Layer
- Executive Dashboard

---

## Release 2.0

- AI Financial Insights
- Forecasting
- Narrative Generation
- Copilot
- Financial Chat

---

## Release 3.0

- XBRL
- SEC
- CVM
- IFRS
- SAP Integration
- Oracle Integration

---

# Documentation

Project documentation is organized as:

```
docs/

architecture/

bootstrap/

adr/

api/

user-guide/
```

---

# Status

Current Stage

Architecture Completed

Implementation Phase

---

# Vision

Build a reusable platform capable of processing financial statements from any public company while maintaining a unified canonical model for analytics and decision support.

---

# License

MIT License.
