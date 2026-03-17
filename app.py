import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Product Analysis", layout="wide")

st.title("🎯 Product Performance Analysis")
st.markdown("A concise look at **Sales**, **Margins**, and **Growth**.")

data = {
    'Category': ['Electronics', 'Furniture', 'Office Supplies', 'Tech Gadgets'],
    'Monthly_Sales': [8500, 6200, 4100, 9300],
    'Profit_Margin': [15, 12, 25, 20], # Percentage
    'Growth_Rate': [2.5, -1.2, 0.5, 4.8]
}
df = pd.DataFrame(data)

col1, col2, col3 = st.columns(3)
total_sales = df['Monthly_Sales'].sum()
avg_margin = df['Profit_Margin'].mean()

col1.metric("Total Revenue", f"${total_sales:,}")
col2.metric("Average Margin", f"{avg_margin}%")
col3.metric("Top Performer", "Tech Gadgets")

st.divider()

left_col, right_col = st.columns(2)

with left_col:
    st.subheader("Revenue by Category")
  
    st.bar_chart(data=df, x='Category', y='Monthly_Sales')

with right_col:
    st.subheader("Profitability Analysis (%)")
    
    st.area_chart(data=df, x='Category', y='Profit_Margin')

st.subheader("Growth Distribution")
st.line_chart(data=df, x='Category', y='Growth_Rate')

st.info("💡 Analysis: Tech Gadgets are driving both growth and revenue.")