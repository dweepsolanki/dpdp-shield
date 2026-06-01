# DPDP Shield — DPDP Act Compliance Monitoring PoC

> A Streamlit-based compliance monitoring dashboard that automates consent validation, risk scoring, and audit trail generation aligned with India's Digital Personal Data Protection (DPDP) Act 2023.

---

# Overview

DPDP Shield is a Proof-of-Concept (PoC) compliance monitoring platform built to demonstrate how financial institutions and regulated organizations can automate operational compliance workflows under India's Digital Personal Data Protection (DPDP) Act 2023.

The platform ingests transactional and operational access records, validates customer consent, classifies compliance risk levels, flags violations, and generates downloadable audit trails for regulatory review.

This project was designed as a lightweight, rapidly deployable RegTech solution for BFSI environments such as Urban Cooperative Banks (UCBs).

---

# Key Features

- Automated DPDP consent validation
- Real-time compliance monitoring
- High / Medium / Low risk scoring engine
- Non-compliant record detection
- Compliance KPI dashboard
- Downloadable audit trail reports
- Consent-aware access monitoring
- Third-party access risk classification
- Streamlit-powered interactive UI
- Lightweight zero-infrastructure architecture
- Demo-ready compliance visualization

---

# Tech Stack

| Category | Technologies |
|---|---|
| Frontend | Streamlit |
| Backend | Python |
| Data Processing | pandas |
| Database | CSV Flat File |
| AI/ML | Rule-based Risk Engine |
| Deployment | Streamlit Cloud Ready |
| Security | Consent Validation + Risk Scoring |
| Language | Python 3 |

---

# Problem Statement

India's DPDP Act 2023 introduces strict obligations for organizations handling personal data.

Financial institutions must:
- validate customer consent
- monitor data access
- detect policy violations
- maintain audit trails
- demonstrate accountability

This PoC demonstrates how those requirements can be operationalized using automated compliance workflows.

---

# System Architecture

text id="d9o5lt" CSV Data Source         │         ▼ Data Ingestion Layer         │         ▼ DPDP Consent Validation Engine         │         ▼ Risk Scoring Engine         │         ▼ Compliance Status Classification         │         ▼ Audit Trail Generation         │         ▼ Streamlit Dashboard + CSV Export 

---

# Risk Scoring Logic

| Condition | Risk Level |
|---|---|
| consent_status = No | High |
| data_accessed_by = ThirdPartyService | Medium |
| All other compliant accesses | Low |

## Compliance Rules

- High Risk → Non-Compliant
- Medium/Low Risk → Compliant

---

# Security & Privacy Features

- Consent violation detection
- Third-party access monitoring
- Audit trail generation
- Data minimization in exports
- No hardcoded secrets
- Input normalization & sanitization
- Compliance-focused architecture
- DPDP accountability alignment

---

# Dashboard Features

The dashboard provides:

- compliance metrics
- risk distribution analysis
- violation counts
- audit-ready tables
- downloadable reports
- operational monitoring visibility

Designed for:
- compliance officers
- auditors
- banking administrators
- regulatory stakeholders

---

# Folder Structure

text id="o9k6cy" dpdp_compliance_poc/ ├── app.py ├── ucb_data.csv ├── requirements.txt ├── README.md ├── LICENSE └── .gitignore 

---

# Installation & Setup

## Clone Repository

bash id="m1k5ph" git clone https://github.com/YOUR_USERNAME/dpdp-shield.git cd dpdp-shield 

## Create Virtual Environment

bash id="d4w7sa" python -m venv .venv source .venv/bin/activate 

## Install Dependencies

bash id="p3k7xm" pip install -r requirements.txt 

## Run Application

bash id="h8t4lw" streamlit run app.py 

---

# Requirements

Create requirements.txt:

text id="e2q5fz" streamlit>=1.32.0 pandas>=2.0.0 

---

# Future Enhancements

- ML-based anomaly detection
- FastAPI REST backend
- PostgreSQL integration
- OAuth2 / SSO authentication
- Kafka real-time monitoring
- Alerting system integration
- Multi-tenant SaaS architecture
- LLM-generated audit summaries
- Consent lifecycle management
- Data lineage tracking
- Role-based access control
- Docker containerization
- GitHub Actions CI/CD

---

# Use Cases

- Banking compliance monitoring
- BFSI audit automation
- DPDP readiness assessments
- Consent governance workflows
- Third-party access monitoring
- Internal compliance operations

---

# Repository Topics

text id="y4v8mb" dpdp dpdp-act-2023 compliance streamlit python regtech fintech audit-trail consent-management risk-scoring data-privacy bfsi governance india-privacy-law 

---

# Disclaimer

This repository is a Proof-of-Concept designed for compliance workflow demonstration purposes.

The included dataset is synthetic and does not contain real customer financial information.

---

# Author

Dweep Solanki  
Cybersecurity • Privacy Engineering • RegTech • Compliance Automation • Python Development

---

# License

This project is licensed under the MIT License.