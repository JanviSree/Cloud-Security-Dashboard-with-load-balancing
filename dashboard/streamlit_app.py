import streamlit as st
import requests
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Multi-API Dashboard",
    layout="wide",
    page_icon="📊",
    initial_sidebar_state="expanded"
)

# Custom CSS for background and styling
st.markdown(
    """
    <style>
    body {
        background-color: #f0f2f6;
    }
    .stMetric {
        font-size: 20px;
    }
    .metric-label, .metric-value {
        color: #2c3e50;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Sidebar
st.sidebar.title("Navigation")
option = st.sidebar.radio("Select view:", ["Dashboard", "Service Data"])

# API URLs
API1_URL = "http://api_service_1:5000/data"
API2_URL = "http://api_service_2:5000/data"

def fetch_data(url):
    try:
        resp = requests.get(url, timeout=5)
        resp.raise_for_status()
        return resp.json()
    except:
        return None

data1 = fetch_data(API1_URL)
data2 = fetch_data(API2_URL)

if option == "Dashboard":
    st.title("📊 Multi-API Dashboard")

    # Metrics cards
    col1, col2 = st.columns(2)
    if data1:
        col1.metric("Service-1 Total", sum(data1["data"]))
    else:
        col1.metric("Service-1 Total", "N/A")
    
    if data2:
        col2.metric("Service-2 Total", sum(data2["data"]))
    else:
        col2.metric("Service-2 Total", "N/A")
    
    st.markdown("---")

    # Charts side by side
    chart_col1, chart_col2 = st.columns(2)
    if data1:
        df1 = pd.DataFrame({"Index": range(len(data1["data"])), "Value": data1["data"]})
        fig1 = px.bar(
            df1,
            x="Index",
            y="Value",
            title="Service-1 Data",
            color="Value",
            color_continuous_scale="Blues"
        )
        chart_col1.plotly_chart(fig1, use_container_width=True)

    if data2:
        df2 = pd.DataFrame({"Index": range(len(data2["data"])), "Value": data2["data"]})
        fig2 = px.bar(
            df2,
            x="Index",
            y="Value",
            title="Service-2 Data",
            color="Value",
            color_continuous_scale="Reds"
        )
        chart_col2.plotly_chart(fig2, use_container_width=True)

elif option == "Service Data":
    st.title("Service Details")
    if data1:
        st.subheader("Service-1 Data")
        st.dataframe(pd.DataFrame(data1["data"], columns=["Value"]))
    else:
        st.warning("No data available for Service-1")
    
    if data2:
        st.subheader("Service-2 Data")
        st.dataframe(pd.DataFrame(data2["data"], columns=["Value"]))
    else:
        st.warning("No data available for Service-2")
