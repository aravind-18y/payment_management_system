import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import csv
import seaborn as sns
import streamlit as st

df = pd.read_csv('payments.csv')
df["Date"] = pd.to_datetime(df["Date"])

month_map = {
    "january" : 1,"february" : 2,"march" : 3,"april" : 4,"may" : 5,"june" : 6,"july" : 7,"august" : 8,"september" : 9,"october" : 10,"november" : 11,"december" : 12, "all months" :0
}
month_input = st.selectbox("Select Month",month_map.keys())
st.write("you selected : ",month_input.capitalize())

if month_input == "all months":
    month_data = df
else:
    month_data = df[df["Date"].dt.month == month_map[month_input]]



if month_data.empty:
    st.write("No data found for this month")
    st.stop()

else:
    summary = month_data.groupby("Category")["Amount"].sum().to_frame().reset_index()
    summary.columns = ["Category","Amount"]
    st.write(summary)
    st.write("Total Amount : ",month_data["Amount"].sum())
    st.write("Average Amount spent per day in this month : ",round(month_data["Amount"].mean(),2))
    sorted_summary = summary.sort_values(by="Amount",ascending=False).reset_index(drop=True)
    top_category = sorted_summary.iloc[0]
    st.success(f"Top category spent the most: {top_category["Category"]} with {top_category["Amount"]}" )

    if len(sorted_summary) > 1:
        second_category = sorted_summary.iloc[1]
        st.info(f"second category spent the most: {second_category["Category"]} with {second_category["Amount"]}" )
    
    if len(sorted_summary) > len(sorted_summary)-1:
        least_category = sorted_summary.iloc[len(sorted_summary)-1]
        st.warning(f"least spending category: {least_category["Category"]} with {least_category["Amount"]}" )

    c1,c2 = st.columns(2)

    with c1:
        fig1, ax1 = plt.subplots()
        ax1.pie(summary["Amount"], labels=summary["Category"] , autopct= '%1.1f%%', startangle=90)
        ax1.set_title(f"Pie chart of Daily payments - {month_input.capitalize()}")
        st.pyplot(fig1)
        

    with c2:
        daily_data = month_data.groupby("Date")["Amount"].sum().to_frame().reset_index()

        fig2, ax2 = plt.subplots(figsize=(8,5))
        ax2.bar(daily_data["Date"], daily_data["Amount"], color="skyblue", edgecolor="black")


        ax2.set_title(f"Bar chart of Daily payments - {month_input.capitalize()}",fontsize=12, fontweight="bold")
        ax2.set_xlabel("Date",fontsize=12)
        ax2.set_ylabel("Amount",fontsize=12)
        plt.xticks(rotation=45)
        plt.tight_layout()

        st.pyplot(fig2)










