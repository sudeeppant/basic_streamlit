import seaborn as sns
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt


df = sns.load_dataset('tips')
fig, ax= plt.subplots()
sns.scatterplot(data=df, x='total_bill', y='tip', ax=ax)
st.pyplot(fig)

fig2, ax2=plt.subplots()
sns.scatterplot(data=df, x='total_bill', y= 'tip', hue='day', ax=ax2)
st.pyplot(fig2)

a=sns.relplot(data=df, x="total_bill", y="tip", hue="day")
st.pyplot(a)