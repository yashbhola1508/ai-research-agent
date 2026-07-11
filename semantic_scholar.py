import requests
import time
import os
from dotenv import load_dotenv

load_dotenv()

SEMANTIC_SCHOLAR_KEY = os.getenv("SEMANTIC_SCHOLAR_KEY")

def search_papers(topic, limit=10):
    url = "https://api.semanticscholar.org/graph/v1/paper/search"
    
    params = {
        "query": topic,
        "limit": limit,
        "fields": "title,authors,abstract,year,citationCount,externalIds"
    }
    
    headers = {}
    if SEMANTIC_SCHOLAR_KEY:
        headers["x-api-key"] = SEMANTIC_SCHOLAR_KEY
    
    for attempt in range(3):
        try:
            response = requests.get(url, params=params, headers=headers, timeout=20)
            print("KEY LOADED:", SEMANTIC_SCHOLAR_KEY is not None)
            print("STATUS CODE:", response.status_code)
            print("RESPONSE:", response.text[:300])
            
            if response.status_code == 429:
                print(f"Rate limited, waiting... attempt {attempt+1}")
                time.sleep(10)
                continue
            
            data = response.json()
            
            papers = []
            for paper in data.get("data", []):
                papers.append({
                    "title": paper.get("title", "No title"),
                    "authors": ", ".join([a["name"] for a in paper.get("authors", [])]),
                    "abstract": paper.get("abstract", "No abstract available"),
                    "year": paper.get("year", "N/A"),
                    "citations": paper.get("citationCount", 0)
                })
            
            return papers
        
        except Exception as e:
            print("ERROR:", e)
            return []
    
    return []