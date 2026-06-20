import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import random

st.set_page_config(page_title="DevOps AutoPilot", layout="wide")
st.title("🚀 DevOps AutoPilot")
st.markdown("**Elite Autonomous CI/CD & Infrastructure Agent** | *Trust Nothing, Automate Everything*")

# Sidebar
st.sidebar.header("Pipeline Status")
pipelines = ["main-build", "feature-deploy", "api-tests", "infra-prod"]
selected_pipeline = st.sidebar.selectbox("Select Pipeline", pipelines)

if st.sidebar.button("🔍 Simulate Failure"):
    st.session_state.failure_detected = True
    st.session_state.incident_id = f"INC-{random.randint(1000,9999)}"

# Main tabs
tab1, tab2, tab3 = st.tabs(["Pipeline Monitoring", "Incident Analysis", "Historical Incidents"])

with tab1:
    st.header("Live Pipeline Monitoring")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Build Success Rate", "94.2%", "-2.1%")
    with col2:
        st.metric("Avg Deployment Time", "4m 12s", "↑ 45s")
    with col3:
        st.metric("Active Failures", "2", "P1: 1")

    if 'failure_detected' in st.session_state and st.session_state.failure_detected:
        st.error("🚨 FAILURE DETECTED in " + selected_pipeline)
        failure_type = random.choice(["build_error", "test_failure", "dependency_issue", "infra_fault"])
        st.info(f"Classified as: **{failure_type.upper()}**")

with tab2:
    st.header("Root Cause Analysis & Auto-Remediation")
    
    if 'failure_detected' in st.session_state and st.session_state.failure_detected:
        st.subheader("Diagnosis")
        diagnosis = {
            "build_error": "[main.py:45] SyntaxError after commit abc1234",
            "test_failure": "[tests/auth_test.py:112] Assertion failed - commit def5678",
            "dependency_issue": "requirements.txt: pandas==2.1 → conflict after commit ghi9012",
            "infra_fault": "Terraform: EC2 instance timeout - commit jkl3456"
        }[failure_type]
        
        st.code(diagnosis, language="text")
        
        st.subheader("Auto-Remediation Action")
        if st.button("🚀 Execute Auto-Fix"):
            st.success("✅ Remediation completed")
            st.session_state.failure_detected = False
            
            report = {
                'incident_id': st.session_state.incident_id,
                'severity': 'P1' if failure_type in ['build_error', 'infra_fault'] else 'P2',
                'root_cause': diagnosis,
                'action_taken': f"Auto-fixed {failure_type}",
                'resolution_time': '2m 14s',
                'prevention_recommendation': 'Add pre-commit hooks / pin dependencies'
            }
            st.json(report)

with tab3:
    st.header("Incident History")
    data = {
        'Incident ID': ['INC-7821', 'INC-7819', 'INC-7815'],
        'Pipeline': ['main-build', 'api-tests', 'infra-prod'],
        'Failure Type': ['test_failure', 'dependency_issue', 'build_error'],
        'Root Cause': ['auth_test.py:89', 'pandas version', 'Dockerfile:23'],
        'Status': ['Resolved', 'Resolved', 'Resolved']
    }
    df = pd.DataFrame(data)
    st.dataframe(df, use_container_width=True)
    
    if st.button("📊 Show Trends"):
        fig = px.bar(df, x='Pipeline', color='Failure Type', title="Recent Incidents")
        st.plotly_chart(fig)

st.caption("DevOps AutoPilot v1.0 • Zero-Touch Incident Response")