import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Personal Expense Tracker", layout="wide")

st.title("💰 Personal Expense Tracker Dashboard")

# -------------------------------
# File Upload
# -------------------------------
uploaded_file = st.file_uploader("Upload your expense CSV file", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("📄 Raw Data")
    st.dataframe(df)

    # -------------------------------
    # Data Preprocessing
    # -------------------------------
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"])
        df["Month"] = df["Date"].dt.to_period("M").astype(str)

    if "Category" not in df.columns:
        st.warning("No Category column found. Creating default category.")
        df["Category"] = "Other"

    # -------------------------------
    # Category Selection / Editing
    # -------------------------------
    st.subheader("🗂 Expense Categories")

    categories = df["Category"].unique()
    selected_category = st.selectbox("Filter by Category", ["All"] + list(categories))

    if selected_category != "All":
        filtered_df = df[df["Category"] == selected_category]
    else:
        filtered_df = df

    # -------------------------------
    # Spending Distribution (Pie Chart)
    # -------------------------------
    st.subheader("🥧 Spending Distribution")

    category_sum = filtered_df.groupby("Category")["Amount"].sum()

    fig1, ax1 = plt.subplots()
    ax1.pie(category_sum, labels=category_sum.index, autopct="%1.1f%%")
    ax1.set_title("Spending by Category")

    st.pyplot(fig1)

    # -------------------------------
    # Monthly Trend (Line Chart)
    # -------------------------------
    if "Month" in filtered_df.columns:

        st.subheader("📈 Monthly Expense Trend")

        monthly_sum = filtered_df.groupby("Month")["Amount"].sum()

        fig2, ax2 = plt.subplots()
        ax2.plot(monthly_sum.index, monthly_sum.values)
        ax2.set_xlabel("Month")
        ax2.set_ylabel("Total Expense")
        ax2.set_title("Monthly Expense Trend")
        plt.xticks(rotation=45)

        st.pyplot(fig2)

    # -------------------------------
    # Budget Alert System
    # -------------------------------
    st.subheader("🎯 Budget Analysis")

    total_expense = filtered_df["Amount"].sum()
    budget_limit = st.number_input("Enter Your Monthly Budget", min_value=0.0, value=10000.0)

    st.write("### Total Expense:", total_expense)

    if total_expense > budget_limit:
        st.error("⚠️ You have exceeded your budget!")
    else:
        st.success("✅ You are within your budget.")

    # -------------------------------
    # Summary Insights
    # -------------------------------
    st.subheader("📊 Summary Insights")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Expenses", f"₹ {total_expense:.2f}")
    col2.metric("Highest Expense Category", category_sum.idxmax())
    col3.metric("Average Expense", f"₹ {filtered_df['Amount'].mean():.2f}")

else:
    st.info("Please upload a CSV file to begin.")




















