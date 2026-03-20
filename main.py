from fastapi import FastAPI
import requests
import os
from dotenv import load_dotenv
import json
import feedparser

load_dotenv()

app = FastAPI()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def clean_llm_output(text):
    try:
        start = text.find("{")
        end = text.rfind("}")+1

        if start == -1 or end == -1:
            return None 
        json_str = text[start:end]
        return json.loads(json_str)
    except Exception as e:
        print("RAW LLM OUTPUT:", text)
        return None 




def generate_company_data(company_name, raw_summary):
    prompt = f"""
    You are a company data API.

    Generate accurate company information.

    Company: {company_name}

    Do NOT use news.
    Do NOT mention recent events.

    Return ONLY JSON:
    {{
    "summary": "1 clear sentence",
    "industry": "specific category",
    "description": "2-3 lines about what the company does"
    }}
    """

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        },
        
        json={
            "model": "llama-3.1-8b-instant",
            "messages":[
                {"role": "user","content":prompt}
            ]

        }
    )
    data = response.json()

    try:
        content = data["choices"][0]["message"]["content"]
        cleaned = clean_llm_output(content)
        if cleaned:
            return cleaned
        else:
            return {
                "summary": f"{company_name} is a well-known company.",
                "industry": "Unknown",
                "description": "No structured data available."
            }
    except Exception as e:
        return {"error": f"LLM failed: {str(e)}"}
    
def get_company_news(name):
    try:
        url = f"https://news.google.com/rss/search?q={name}"
        feed = feedparser.parse(url)
        

        news = []
        for entry in feed.entries[:5]:
            news.append(entry.title.split(" - ")[0])
        return news
    except Exception as e:
        return []


   

@app.get("/api/company")
def get_company(name: str):
    url = "https://api.duckduckgo.com/"

    params ={
        "q": name,
        "format":"json"
    }



    response = requests.get(url, params=params)

    data = response.json()

    raw_summary = data.get("AbstractText","")
    news = get_company_news(name)
    combined_context = f"""
    Company: {name}
    """
    ai_output = generate_company_data(name,combined_context)

    if isinstance(ai_output, dict):
        result = ai_output
    else:
        result = {}

    return {
        "company": name,
        **result,
        "news": news[:3]
    }