import seaborn as sns
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.title("Tips on Total Bill Amount")
st.header("Total Bill and Tip Data")
df= sns.load_dataset("tips")
st.dataframe(df.head(11))
fig, ax = plt.subplots()
sns.scatterplot (data=df, x="total_bill", y="tip",hue="day", ax=ax)
st.pyplot(fig)

 
st.title("Passenger and Year Relationship Analysis" ) 
st.subheader("Airline Passenger Data")
df2=sns.load_dataset("flights")
st.dataframe(df2.head(11))
fig2, ax2 = plt.subplots()
sns.lineplot(data=df2, x="year", y="passengers",ax=ax2,hue="month")
st.pyplot(fig2)
