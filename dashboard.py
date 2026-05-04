import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(page_title="Review Dashboard", layout="wide")

st.title("📊 Review Dashboard")

conn = sqlite3.connect("data/reviews.db")

df = pd.read_sql_query("SELECT * FROM reviews", conn)

conn.close()

if df.empty:
    st.warning("No data yet — run main.py first.")
else:
    st.dataframe(df)
    st.bar_chart(df["location"].value_counts())