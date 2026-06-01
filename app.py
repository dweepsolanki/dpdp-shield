import streamlit as st
import pandas as pd

st.set_page_config(page_title="DPDP Compliance PoC", layout="wide")

st.title("AI-Powered DPDP-Based Compliance Monitoring PoC")
st.markdown("**by YellowSense Technologies Pvt Ltd**")

st.write("This PoC demonstrates DPDP-aware compliance monitoring, consent checks, and audit trails.")

# Custom CSS for light yellow background & black text
st.markdown(
    """
    <style>
    .stApp {
        background-color: #FFF8DC; /* light yellow (cornsilk) */
        color: #000000;
    }
    h1, h2, h3, h4, h5, h6, p, span, label {
        color: #000000 !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)
# Custom CSS for light download button

st.markdown(
    """
    <style>
    /* Style the download button */
    div.stDownloadButton > button {
        background-color: #FFF2B2 !important; /* soft light yellow */
        color: #000000 !important;
        border: 1px solid #000000 !important;
        border-radius: 6px;
        padding: 0.5em 1em;
        font-weight: 600;
    }

    div.stDownloadButton > button:hover {
        background-color: #FFE08A !important;
        color: #000000 !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Load mock UCB data
df = pd.read_csv("ucb_data.csv")

st.markdown("### 📄 Sample UCB Operational Data")
st.dataframe(df)

# DPDP Consent Compliance Check
st.markdown("### 🛡️ DPDP Consent Compliance Check")

df["dpdp_violation"] = df["consent_status"].apply(
    lambda x: "Yes" if x.strip().lower() == "no" else "No"
)

violations = df[df["dpdp_violation"] == "Yes"]

st.metric(
    label="DPDP Consent Violations Detected",
    value=len(violations)
)

if len(violations) > 0:
    st.error("DPDP violations detected: Access without valid consent")
    st.dataframe(violations)
else:
    st.success("No DPDP consent violations detected")

# Risk Scoring & Compliance Status
st.markdown("### ⚠️ Risk Scoring & Compliance Status")

def assign_risk(row):
    if row["consent_status"].strip().lower() == "no":
        return "High"
    elif row["data_accessed_by"] == "ThirdPartyService":
        return "Medium"
    else:
        return "Low"

df["risk_level"] = df.apply(assign_risk, axis=1)

df["compliance_status"] = df["risk_level"].apply(
    lambda x: "Non-Compliant" if x == "High" else "Compliant"
)

risk_summary = df["risk_level"].value_counts()

col1, col2, col3 = st.columns(3)

col1.metric("High Risk", risk_summary.get("High", 0))
col2.metric("Medium Risk", risk_summary.get("Medium", 0))
col3.metric("Low Risk", risk_summary.get("Low", 0))

st.markdown("#### 🧾 Record-level Compliance Status")
st.dataframe(df)
# Audit Trail Generation
st.markdown("### 📑 DPDP-Compliant Audit Trail")

audit_df = df[[
    "customer_id",
    "transaction_type",
    "consent_status",
    "data_accessed_by",
    "risk_level",
    "compliance_status",
    "timestamp"
]].copy()

st.dataframe(audit_df)

# Download audit report
csv = audit_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Audit Report (CSV)",
    data=csv,
    file_name="dpdp_compliance_audit_report.csv",
    mime="text/csv"
)

