import os
import requests
from crewai.tools import tool
from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings

@tool("web_search")
def web_search(query: str) -> str:
    """
    Search the web for recent, factual market intelligence.
    Use this tool to find:
    - Industry trends
    - Competitor activity
    - Market growth signals
    - Regulatory or technology changes
    """

    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        return "ERROR: TAVILY_API_KEY not set in environment variables."

    url = "https://api.tavily.com/search"
    payload = {
        "query": query,
        "max_results": 5,
        "search_depth": "advanced"
    }
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(
            url,
            json=payload,
            headers=headers,
            timeout=10
        )
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        return f"Web search failed: {str(e)}"

    data = response.json()

    # Clean, agent-friendly output
    results = []
    for item in data.get("results", []):
        title = item.get("title", "")
        content = item.get("content", "")
        url = item.get("url", "")
        results.append(f"- {title}\n  {content}\n  Source: {url}")

    if not results:
        return "No relevant market data found."

    return "\n\n".join(results)





FAISS_PATH = "vector_store/faiss_index"

@tool("rag_search")
def rag_search(query: str) -> str:
    """
    Retrieve internal organizational knowledge using
    FAISS + Gemini embeddings.
    """

    if not os.path.exists(FAISS_PATH):
        return "ERROR: FAISS index not found. Run build_rag_index.py first."

    try:
        embeddings = GoogleGenerativeAIEmbeddings(
            model="models/embedding-001"
        )

        db = FAISS.load_local(
            FAISS_PATH,
            embeddings,
            allow_dangerous_deserialization=True
        )

        docs = db.similarity_search(query, k=4)

    except Exception as e:
        return f"RAG search failed: {str(e)}"

    if not docs:
        return "No relevant internal documents found."

    results = []
    for i, doc in enumerate(docs, 1):
        source = doc.metadata.get("source", "unknown")
        results.append(
            f"[{i}] Source: {source}\n{doc.page_content}"
        )

    return "\n\n".join(results)
