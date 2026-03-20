# 🚀 Real-Time Company Data API (AI-Powered)

##  Overview

This project is an AI-powered API that generates structured company insights by combining real-time web data with LLM-based enrichment.

##  Features

*  Input: Company name
*  AI-generated:

  * Summary
  * Industry
  * Description
*  Real-time news via RSS
*  Clean structured JSON API
*  Simple UI using Streamlit

## Tech Stack

* FastAPI (Backend)
* Groq LLM (AI)
* RSS (Google News)
* Streamlit (Frontend)

## Architecture

User → API → RSS + LLM → Structured Output

## Run Locally

### 1. Backend

```
uvicorn main:app --reload
```

### 2. Frontend

```
streamlit run ui.py
```

## Example API

```
GET /api/company?name=Amazon
```

##  Key Idea

Instead of relying on perfect data sources, this system:

* Aggregates weak signals
* Uses AI to enrich and structure data
* Produces reliable outputs

##  Why this matters


* Handle incomplete data
* Combine multiple sources
* Deliver structured outputs for AI agents
