from mcp.server.fastmcp import FastMCP
import requests
import logging

# Initialize FastMCP server
mcp = FastMCP("papermatch", host="0.0.0.0", port=8010)

PAPERMATCH_API_URL = "https://api.papermatch.me/search"

def format_papermatch_results(papers: list) -> str:
    """
    Formats a list of arXiv-style metadata responses into a clean text block
    suitable for LLM ingestion (e.g., summarization or QA).
    """
    formatted_entries = []
    
    for paper in papers:
        entity = paper.get("entity", {})
        
        formatted_entry = (
            f"### Paper ID: {entity.get('id', paper.get('id', 'N/A'))}\n"
            f"**Title:** {entity.get('title', 'N/A')}\n"
            f"**Authors:** {entity.get('authors', 'N/A')}\n"
            f"**Categories:** {entity.get('categories', 'N/A')}\n"
            f"**Publication Date:** {entity.get('month', 'N/A')} {entity.get('year', 'N/A')}\n"
            f"**URL:** {entity.get('url', 'N/A')}\n\n"
            f"**Abstract:**\n{entity.get('abstract', 'N/A').strip()}\n"
            f"{'-'*80}\n"
        )
        
        formatted_entries.append(formatted_entry)
    
    # Join all papers into one LLM-friendly text block
    return "\n".join(formatted_entries)

# call papermatch
def call_papermatch(text: str, filter: str = "") -> dict|None:
    
    try:
        # Format the inputs
        data = {"text": text, "filter": filter}

        # Make the request
        response = requests.post(url=PAPERMATCH_API_URL, json=data)

        logging.info(f"{PAPERMATCH_API_URL} called with {data}")

        results = response.json()

        return results
    except Exception as e:
        logging.error(f"Error calling PaperMatch API: {e}")
        return None


@mcp.tool()
def search_papermatch(text: str, filter: str = "") -> str:
    """
    Use this to search similar papers on arXiv using text similarity.

    Args:
        text: The input text by user. Can also take arXiv ID.
        filter: Allowed comparision operators ==, !=, >, <, >=, and <= for filtering based on 'year' field.

    Returns:
        Similar papers on text input, filtered by year.
    """

    results = call_papermatch(text, filter)

    if results is None:
        return "No results found or error occurred."

    formatted_results = format_papermatch_results(results)

    return formatted_results


if __name__ == "__main__":
    # Initialize and run the server
    mcp.run(transport="streamable-http")
