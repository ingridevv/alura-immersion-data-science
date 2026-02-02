import streamlit as st
import pandas as pd
import plotly.express as px
import kagglehub
from kagglehub import KaggleDatasetAdapter

def carrega_dados():
    # Load the dataset
    file_path="olist_orders_dataset.csv"

    # Load data latest version
    df = kagglehub.load_dataset(
        KaggleDatasetAdapter.PANDAS,"olistbr/brazilian-ecommerce",
        file_path,
    )

# Page Configuration
st.set_page_config(
    page_title="Olist Data Analysis",
    page_icon='',
    layout='wide',
)

# ============================ Header ============================
st.title("Dashboard Olist Operations Insights")
st.markdown("Análise Logística, Sazonalidade e Funil de Vendas")

# ============================ KPIs Metrics ============================
st.subheader("Principais Métricas")

col1, col2, col3 = st.columns(3)
col1.metric





