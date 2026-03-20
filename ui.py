import streamlit as st
import requests

st.set_page_config(page_title="Real-Time Company API", layout="wide")

st.title("📡 Real-Time Company Data API")
st.caption("AI-powered structured company insights + live news")

company = st.text_input("Enter company name", "Amazon")

if st.button("Fetch Data"):

    with st.spinner("Fetching data..."):

        response = requests.get(
            "http://127.0.0.1:8000/api/company",
            params={"name": company}
        )

        data = response.json()

        # 🔹 Company Info
        st.header(data.get("company"))

        st.subheader("Summary")
        st.write(data.get("summary"))

        st.subheader("Industry")
        st.write(data.get("industry"))

        st.subheader("Description")
        st.write(data.get("description"))

        # 🔹 News
        st.subheader("📰 Latest News")

        for news in data.get("news", []):
            st.write(f"- {news}")