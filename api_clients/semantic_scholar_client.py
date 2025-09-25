
# api_clients/openalex_client.py
import requests

BASE_URL = "https://api.openalex.org/"

def get_author_by_name(name):
    response = requests.get(f"{BASE_URL}authors", params={"search": name})
    return response.json()

def get_works_by_author(openalex_id):
    response = requests.get(f"{BASE_URL}works", params={"filter": f"author.id:{openalex_id}"})
    return response.json()


# api_clients/semantic_scholar_client.py
import requests

BASE_URL = "https://api.semanticscholar.org/graph/v1/paper/"

def get_paper_by_doi(doi):
    """
    Retrieve paper details from Semantic Scholar by DOI.
    """
    response = requests.get(
        f"{BASE_URL}DOI:{doi}",
        params={"fields": "title,abstract,citationCount"}
    )
    return response.json()