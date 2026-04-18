from pathlib import Path
import requests
from bs4 import BeautifulSoup

def clean_text(text:str) -> str:
    lines = [line.strip() for line in text.splitlines()]
    non_empty_lines = [line for line in lines if line]
    cleaned = "\n".join(non_empty_lines)

    if not cleaned:
        raise ValueError("Extracted text is empty.")
    
    return cleaned


def load_job_description_from_file(path:str) -> str:
    """
    Load a job description from a text file and return it as a string
    """
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"File not found : {path}")
    if not file_path.is_file():
        raise ValueError(f"Path is not a file : {path}")
    content = file_path.read_text(encoding="utf-8").strip()

    return clean_text(content)

def load_job_description_from_url(url:str) -> str:
    
    """
    Fetching job description from url and return clean text
    """
    headers= {"User-Agent": ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
              "AppleWebKit/537.36 (KHTML, like Gecko)"
              "Chrome/124.0.0.0 Safari/537.36"
            )
              }
    response = requests.get(url, headers=headers, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    for tag in soup(["script","style", "noscript"]):
        tag.decompose()

    text = soup.get_text(separator="\n", strip=True)

    return clean_text(text)









    