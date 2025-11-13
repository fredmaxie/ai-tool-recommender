"""
AI Tool Recommender
-------------------

Author: Fred Maxie
Date: November 2025
Description:
    A Streamlit-based AI assistant that recommends AI tools for specific business 
    use cases or challenges. The app sends user-provided input to Anthropic's Claude API, 
    which analyzes the description and suggests relevant AI tools, frameworks, or services.

Key Features:
    - Accepts natural language business scenarios via Streamlit UI
    - Calls Anthropic Claude API for analysis and recommendations
    - Returns structured responses explaining tool selection and potential benefits

Usage:
    1. Set your Anthropic API key in a `.env` file:
       ANTHROPIC_API_KEY=your_api_key_here
    2. Install dependencies:
       pip install -r requirements.txt
    3. Run the app:
       streamlit run main.py
       or
       python -m streamlit run main.py

Notes:
    This project was built as part of an AI Consulting portfolio to demonstrate
    practical integration of LLMs into client-facing advisory tools.
"""

import streamlit as st
from anthropic import Anthropic
import os

from dotenv import load_dotenv
load_dotenv()

# Initialize Anthropic client
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

# Streamlit app layout
st.set_page_config(page_title="AI Tool Recommender", page_icon="🤖", layout="centered")
st.title("🤖 AI Tool Recommender")
st.caption("Built by Fred Maxie — AI Consultant Portfolio Project")

st.write("""
This app helps businesses choose the most appropriate AI tool for their specific use case.
Enter a short description of the problem or opportunity below, and the AI consultant assistant
will recommend suitable tools, explain the reasoning, and suggest possible integrations.
""")

use_case = st.text_area("🧠 Describe your use case:", placeholder="e.g. Summarize and analyze thousands of customer support emails...")

if st.button("Get Recommendation"):
    if not use_case.strip():
        st.warning("Please enter a use case first.")
    else:
        with st.spinner("Analyzing your use case..."):
            prompt = f"""
            You are an experienced AI consultant. A client describes this business use case:
            "{use_case}"

            Recommend the best AI model(s) or platform(s) for this use case.
            Explain:
            1. Which tools you recommend and why
            2. Any alternative options
            3. Implementation considerations
            4. Potential ROI or efficiency gains
            """

            response = client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=600,
                messages=[{"role": "user", "content": prompt}]
            )


            st.success("✅ Recommendation Ready")
            st.markdown("### 📋 Recommended AI Tools & Approach")
            st.write(response.content[0].text)
