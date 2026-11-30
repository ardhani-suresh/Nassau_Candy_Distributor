import streamlit as st
import pandas as pd

st.title("🍬 Nassau Candy Distributor")
st.subheader("Product Line Profitability & Margin Analysis")

file = st.file_uploader("Upload Nassau Candy CSV", type=["csv"])

if file:
    df = pd.read_csv(file)

    st.success("Dataset uploaded successfully!")

    # Key Performance Indicators
    sales = df["Sales"].sum()
    profit = df["Gross Profit"].sum()
    units = df["Units"].sum()
    margin = (profit / sales) * 100 if sales else 0

    st.subheader("Business Performance")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Sales", f"${sales:,.2f}")
    c2.metric("Gross Profit", f"${profit:,.2f}")
    c3.metric("Gross Margin", f"{margin:.2f}%")
    c4.metric("Units Sold", f"{units:,}")

    # Dataset
    st.subheader("Dataset Preview")
    st.dataframe(df.head(10))

    # Division Analysis
    st.subheader("Profit by Division")
    division = df.groupby("Division")["Gross Profit"].sum()
    st.bar_chart(division)

    # Region Analysis
    st.subheader("Profit by Region")
    region = df.groupby("Region")["Gross Profit"].sum()
    st.bar_chart(region)

    # Product Analysis
    st.subheader("Top 10 Profitable Products")
    products = df.groupby("Product Name")["Gross Profit"].sum()
    products = products.sort_values(ascending=False).head(10)
    st.bar_chart(products)

    st.success("Profitability Analysis Completed!")
