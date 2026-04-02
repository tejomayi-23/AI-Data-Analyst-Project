import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("🚢 Data Analytics Project: Customer Behavior Analysis")

# Load dataset
df = pd.read_csv("titanic.csv")

# Show raw data
if st.checkbox("Show Raw Data"):
    st.write(df.head())

# Data cleaning
df = df.dropna()

# Analysis 1: Survival by Gender
st.subheader("Survival Rate by Gender")
gender_survival = df.groupby('Sex')['Survived'].mean()
st.bar_chart(gender_survival)

# Analysis 2: Survival by Class
st.subheader("Survival Rate by Passenger Class")
class_survival = df.groupby('Pclass')['Survived'].mean()
st.bar_chart(class_survival)

# Analysis 3: Age Distribution
st.subheader("Age Distribution")
fig, ax = plt.subplots()
df['Age'].hist(bins=20, ax=ax)
st.pyplot(fig)

# Insights
st.subheader("Key Insights")
st.write("""
- Female passengers had higher survival rate  
- Higher class passengers survived more  
- Majority passengers were young adults  
""")