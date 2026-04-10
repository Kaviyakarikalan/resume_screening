import streamlit as st
import pandas as pd

# Load dataset
df = pd.read_csv("ranked_candidates.csv")

st.title("📄 Resume Screening System")

st.subheader("Top 10 Candidates")

# Sort by score
top_candidates = df.sort_values(by="score", ascending=False).head(10)

# Show table
st.dataframe(top_candidates)

st.subheader("Score Distribution")

st.bar_chart(top_candidates.set_index("ID")["score"])

st.subheader("Full Dataset Preview")

st.dataframe(df.head(20))