import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Simple Sales Tracker", layout="centered")
st.title("Simple Business Analysis")

data = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
    'Electronics': [450, 520, 610, 580, 720, 850],
    'Clothing': [300, 280, 350, 400, 450, 500],
    'Profit': [120, 150, 180, 160, 210, 240]
}
df = pd.DataFrame(data)

total_sales = df['Electronics'].sum() + df['Clothing'].sum()
total_profit = df['Profit'].sum()

col1, col2 = st.columns(2)
col1.metric("Total Yearly Sales", f"${total_sales}")
col2.metric("Total Yearly Profit", f"${total_profit}", delta="+15%")

st.divider()

st.subheader("Sales by Category")

st.bar_chart(df.set_index('Month')[['Electronics', 'Clothing']])

st.subheader("Monthly Profit Trend")

st.line_chart(df.set_index('Month')['Profit'])

st.success("Analysis Complete: Business shows steady growth!")