# AI Tool Recommender

A simple Streamlit app that recommends AI tools for different business use cases.  
Built as a proof-of-concept for AI consulting portfolios.

## Features
- Accepts plain-text descriptions of business problems or goals.
- Uses the Anthropic Claude API to analyze the input.
- Recommends relevant AI tools and explains why each tool is a good fit.

## How It Works
1. User enters a business challenge or use case.
2. The app sends the text to the Claude API.
3. Claude analyzes it and returns tool recommendations.
4. The response is displayed directly in the Streamlit interface.

## Requirements
- Python 3.9+
- Streamlit
- Anthropic API key

## Setup

```bash
# Clone this repo
git clone https://github.com/yourusername/ai-tool-recommender.git
cd ai-tool-recommender

# Install dependencies
pip install -r requirements.txt

# Set your Anthropic API key
setx ANTHROPIC_API_KEY "your_api_key_here"

# Run the app
streamlit run main.py
