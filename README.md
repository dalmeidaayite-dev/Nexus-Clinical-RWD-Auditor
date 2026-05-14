# 🧬 Nexus Clinical & RWD Auditor Pipeline

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![DataOps](https://img.shields.io/badge/Clinical_DataOps-Automated-success.svg)
![Compliance](https://img.shields.io/badge/Compliance-21_CFR_Part_11%20%7C%20Annex_11-critical.svg)

## Overview
The **Nexus Clinical Auditor** is a fully automated, end-to-end computerized system designed to ingest, audit, and transform clinical Real-World Data (RWD) into the **OMOP Common Data Model (CDM) v5.4**. 

Built to replace manual medical data reconciliation with programmatic Python workflows, this architecture drastically reduces cycle times while maintaining strict regulatory compliance for FDA and EMA submissions.

## Core Capabilities
* **Automated Data Diagnostics:** Applies the Khan Data Quality Framework (Conformance, Completeness, Plausibility) to instantly flag temporal anomalies and biological implausibilities.
* **OMOP CDM ETL Integration:** Vectorized Python logic maps raw demographics, visits, conditions, and vitals to standardized OMOP v5.4 architectures.
* **Regulatory Readiness:** Built-in compliance documentation and automated audit trail generation (`WeasyPrint` PDF integration) designed to satisfy **FDA 21 CFR Part 11**, **EMA Annex 11**, and **GDPR/PDPA** requirements.

## Repository Architecture
* `01_generate_dummy_data.py`: Simulates 10,000 clinical records with a deliberate 5% error rate (future dates, impossible vitals).
* `02_execute_khan_audit.py`: The diagnostic engine. Flags discrepancies and outputs exact clinical site queries.
* `03_omop_cdm_etl.py`: Transforms the cleansed dataset into `PERSON`, `VISIT_OCCURRENCE`, `CONDITION_OCCURRENCE`, and `MEASUREMENT` tables.
* `04_generate_pdf_report.py`: Generates the time-stamped, unalterable Audit Log PDF.
* `/regulatory_docs`: Contains the Functional Specification (FS) and Validation Summary Report (VSR) templates.

## Executive Summary
This project demonstrates the transition from reactive data management to proactive, scalable **Clinical Data Science**. By standardizing RWD at scale, cross-functional teams can speak the exact same data language, accelerating downstream analytics and clinical trial outcomes.