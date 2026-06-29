import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(page_title="Supply Chain Alert System", page_icon="⚠️", layout="wide")

WORKFLOW_PATH = Path(__file__).resolve().parent / "assets" / "workflow.json"


st.markdown(
    """
    <style>
    .stApp { background: linear-gradient(135deg, #f8fafc 0%, #edf7f1 100%); }
    .hero {
        padding: 28px;
        border-radius: 18px;
        background: linear-gradient(120deg, #14532d, #0f766e);
        color: white;
        margin-bottom: 20px;
    }
    .hero h1 { margin: 0; font-size: 42px; font-weight: 900; }
    .hero p { font-size: 17px; line-height: 1.55; }
    .metric-card {
        background: white;
        border: 1px solid #dbe4e0;
        border-left: 7px solid #16a34a;
        border-radius: 14px;
        padding: 18px;
        box-shadow: 0 12px 28px rgba(15, 23, 42, .08);
    }
    .metric-label { color: #64748b; font-size: 12px; font-weight: 800; text-transform: uppercase; }
    .metric-value { color: #0f172a; font-size: 30px; font-weight: 900; margin-top: 4px; }
    </style>
    """,
    unsafe_allow_html=True,
)


st.markdown(
    """
    <div class="hero">
      <h1>Supply Chain Disruption Alert System</h1>
      <p>
        AI-powered early-warning workflow that converts supplier news into risk scores, Airtable
        records, and Slack alerts. Built by Miritika Sivasankaran for procurement and supply chain teams.
      </p>
    </div>
    """,
    unsafe_allow_html=True,
)

metrics = [
    ("Monitoring cycle", "60 min"),
    ("Slack alert threshold", "7/10"),
    ("Early-warning window", "24-72h"),
    ("Analyst hours saved/year", "625+"),
]
cols = st.columns(4)
for col, (label, value) in zip(cols, metrics):
    col.markdown(
        f"<div class='metric-card'><div class='metric-label'>{label}</div><div class='metric-value'>{value}</div></div>",
        unsafe_allow_html=True,
    )

with open(WORKFLOW_PATH, "r", encoding="utf-8") as file:
    workflow = json.load(file)

nodes = workflow.get("nodes", [])
node_df = pd.DataFrame(
    [
        {
            "Step": i + 1,
            "Node": node.get("name", ""),
            "Type": node.get("type", "").replace("n8n-nodes-base.", ""),
        }
        for i, node in enumerate(nodes)
    ]
)

tab_overview, tab_workflow, tab_simulator, tab_json = st.tabs(
    ["Overview", "Workflow", "Risk Simulator", "JSON"]
)

with tab_overview:
    st.subheader("Problem and Objective")
    st.write(
        "Procurement teams often discover supplier disruptions too late. This workflow automates "
        "supplier news monitoring, uses an LLM to convert articles into structured risk intelligence, "
        "logs every event, and escalates high-risk cases to Slack."
    )

    left, right = st.columns(2)
    with left:
        st.markdown("#### Tools")
        st.write("- n8n\n- Airtable\n- NewsAPI\n- Groq Llama 3\n- Slack")
    with right:
        st.markdown("#### Risk categories")
        st.write(
            "- Logistics disruption\n- Labor strike\n- Factory shutdown\n- Political or regulatory restriction\n"
            "- Cybersecurity incident\n- Natural disaster\n- Geopolitical risk"
        )

    sample = pd.DataFrame(
        {
            "Risk Level": ["Low", "Medium", "High", "Critical"],
            "Score Range": ["1-3", "4-6", "7-8", "9-10"],
            "Action": ["Log only", "Monitor", "Slack alert", "Urgent escalation"],
            "Count": [12, 8, 5, 2],
        }
    )
    fig = px.bar(sample, x="Risk Level", y="Count", color="Risk Level", text="Action")
    st.plotly_chart(fig, use_container_width=True)

with tab_workflow:
    st.subheader("n8n Workflow Steps")
    st.dataframe(node_df, use_container_width=True, hide_index=True)
    st.write(
        "Flow: Schedule Trigger → Airtable supplier list → NewsAPI article search → Groq risk scoring "
        "→ parse JSON → Airtable risk log → Slack alert when score is 7 or above."
    )

with tab_simulator:
    st.subheader("Supplier Risk Alert Simulator")
    supplier = st.text_input("Supplier name", "ABC Components")
    region = st.selectbox("Region", ["India", "China", "Europe", "United States", "Middle East", "Global"])
    risk_type = st.selectbox(
        "Risk type",
        ["Logistics disruption", "Labor strike", "Factory shutdown", "Regulatory change", "Natural disaster", "Cybersecurity incident"],
    )
    score = st.slider("Risk score", 1, 10, 7)

    if score >= 9:
        level = "Critical"
        st.error("Urgent escalation required")
    elif score >= 7:
        level = "High"
        st.warning("Slack alert should be sent")
    elif score >= 4:
        level = "Medium"
        st.info("Monitor the supplier")
    else:
        level = "Low"
        st.success("Log only")

    st.code(
        f"""Supplier Risk Alert
Supplier: {supplier}
Region: {region}
Risk Score: {score}/10
Risk Level: {level}
Risk Type: {risk_type}
Recommended Action: Confirm ETA, check backup supplier, and update procurement owner.""",
        language="text",
    )

with tab_json:
    st.subheader("Workflow JSON Preview")
    st.json(workflow)

st.divider()
st.write("Built by Miritika Sivasankaran | Data Analyst and aspiring AI Software Engineer")
