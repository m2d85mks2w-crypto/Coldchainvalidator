import streamlit as st
import pandas as pd
from validator import validate_df
from genai_report import generate_report

st.title("Cold Chain Validator")

uploaded = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded:
    df = pd.read_csv(uploaded, encoding='latin1')
    st.write("Preview:", df.head())
    
    is_valid, messages = validate_df(df)
    
    for m in messages:
        st.write(m)
    
    if is_valid:
        st.success("PASS - Cold chain is OK")
    else:
        st.error("FAIL - Problem found")
    
    report = generate_report(is_valid, messages, df)
    st.text(report)
    st.download_button("Download Report", report, "report.txt")
    st.subheader("Temperature Graph")
    st.line_chart(df["temp_c"])

    st.subheader("Humidity Graph")
    st.line_chart(df["humidity"])

    st.subheader("Pressure Graph")
    st.line_chart(df["pressure"])
