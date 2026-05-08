import streamlit as st
import pandas as pd
import mysql.connector
import plotly.express as px

# MySQL Connection
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="phonepe"
)

st.set_page_config(page_title="PhonePe Transaction Insights", layout="wide")

st.title("📊 PhonePe Transaction Insights Dashboard")
st.write("Analysis of Transactions and Payment Trends using MySQL + Streamlit")

# ---------------------------------------------------
# 1. Top 10 States by Transaction Amount
# ---------------------------------------------------

st.header("1. Top 10 States by Transaction Amount")

query1 = """
SELECT state,
SUM(transaction_amount) AS total_transaction_amount
FROM aggregated_transaction
GROUP BY state
ORDER BY total_transaction_amount DESC
LIMIT 10;
"""

df1 = pd.read_sql(query1, connection)

fig1 = px.bar(
    df1,
    x="state",
    y="total_transaction_amount",
    title="Top 10 States by Transaction Amount",
    text_auto=True
)

st.plotly_chart(fig1, use_container_width=True)
st.dataframe(df1)

# ---------------------------------------------------
# 2. Most Popular Payment Type
# ---------------------------------------------------

st.header("2. Most Popular Payment Type")

query2 = """
SELECT transaction_type,
SUM(transaction_count) AS total_transaction_count
FROM aggregated_transaction
GROUP BY transaction_type
ORDER BY total_transaction_count DESC;
"""

df2 = pd.read_sql(query2, connection)

fig2 = px.pie(
    df2,
    names="transaction_type",
    values="total_transaction_count",
    title="Most Popular Payment Type"
)

st.plotly_chart(fig2, use_container_width=True)
st.dataframe(df2)

# ---------------------------------------------------
# 3. Year-wise Transaction Growth
# ---------------------------------------------------

st.header("3. Year-wise Transaction Growth")

query3 = """
SELECT year,
SUM(transaction_amount) AS yearly_total
FROM aggregated_transaction
GROUP BY year
ORDER BY year;
"""

df3 = pd.read_sql(query3, connection)

fig3 = px.line(
    df3,
    x="year",
    y="yearly_total",
    title="Year-wise Transaction Growth",
    markers=True
)

st.plotly_chart(fig3, use_container_width=True)
st.dataframe(df3)

# ---------------------------------------------------
# 4. Quarter-wise Transaction Analysis
# ---------------------------------------------------

st.header("4. Quarter-wise Transaction Analysis")

query4 = """
SELECT quarter,
SUM(transaction_amount) AS quarterly_total
FROM aggregated_transaction
GROUP BY quarter
ORDER BY quarter;
"""

df4 = pd.read_sql(query4, connection)

fig4 = px.bar(
    df4,
    x="quarter",
    y="quarterly_total",
    title="Quarter-wise Transaction Analysis",
    text_auto=True
)

st.plotly_chart(fig4, use_container_width=True)
st.dataframe(df4)

# ---------------------------------------------------
# Close Connection
# ---------------------------------------------------

connection.close()