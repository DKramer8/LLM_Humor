
import json
import re
import base64
import requests
from pathlib import Path

# -------------------------------------------------------------
# -------------------------------------------------------------
# Globals
# -------------------------------------------------------------
# -------------------------------------------------------------

OWNER = "derphilipp"
REPO = "Flachwitze"
OUTPUT = Path(__file__).resolve().parents[1] / "Data" / "Jokes" / "jokes_ger_raw.jsonl"
API = f"https://api.github.com/repos/{OWNER}/{REPO}"
HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "LLM Humor studentisches Forschungsprojekt"
}


# -------------------------------------------------------------
# -------------------------------------------------------------
# Functions
# -------------------------------------------------------------
# -------------------------------------------------------------

def get_readme() -> tuple[str, str, str]:
    '''
    Fetches the README.md file from the specified GitHub repository and returns its content, the default branch name, and the SHA of the file.
    '''

    repo_response = requests.get(API, headers=HEADERS)
    repo_response.raise_for_status()
    branch = repo_response.json()["default_branch"]

    url = f"{API}/contents/README.md"
    response = requests.get(
        url,
        headers=HEADERS,
        params={"ref": branch}
    )
    response.raise_for_status()
    data = response.json()

    content = base64.b64decode(data["content"]).decode("utf-8")

    # ChatGPT hat mir dazu geraten branch, url und SHA auch in die JSONL-Datei zu schreiben, damit man später nachvollziehen kann, woher die Witze stammen und welche Version der Readme verwendet wurde.
    # Keine Ahnung, ob es notwendig ist, aber ich habe es zur Sicherheit mal mitgenommen. Schaden tuts ja nicht das einfach noch dabei zu haben.

    return content, branch, data["sha"] 

def extract_jokes(readme: str) -> list[str]:
    '''
    Extracts jokes from the README.md content and returns them as a list of strings. Jokes are expected to be listed as bullet points.
    '''

    jokes = []

    for line in readme.splitlines():
        match = re.match(r"^\s*[-*+]\s+(.+)$", line)

        if match:
            joke = match.group(1).strip()

            if joke:
                jokes.append(joke)

    return jokes

def build_jsonl(jokes: list[str], branch: str, file_sha: str) -> None:
    '''
    Builds a JSONL file with the extracted jokes and their metadata.
    '''

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT.open("w", encoding="utf-8") as file:

        for index, joke in enumerate(jokes, start=1):
            entry = {
                "id": f"joke_{index:04d}",
                "text": joke,
                "source": {
                    "repository": f"{OWNER}/{REPO}",
                    "url": f"https://github.com/{OWNER}/{REPO}",
                    "branch": branch,
                    "readme_blob_sha": file_sha
                }, # annotations uns answer ist erstmal noch vorläufig so. Da wird sich noch was genaueres überlegt
                "annotation": {
                    "is_joke": None,
                    "has_pun": None,
                    "pun_type": [],
                    "punchline_loc": None,
                    "meaning_1": None,
                    "meaning_2": None,
                    "explanation": None
                },
                "answer": {
                    "is_joke": None,
                    "has_pun": None,
                    "pun_type": [],
                    "punchline_loc": None,
                    "meaning_1": None,
                    "meaning_2": None,
                    "explanation": None
                }                
            }

            file.write(
                json.dumps(entry, ensure_ascii=False) + "\n"
            )


# -------------------------------------------------------------
# -------------------------------------------------------------
# Main
# -------------------------------------------------------------
# -------------------------------------------------------------

readme, branch, file_sha = get_readme()
jokes = extract_jokes(readme)

build_jsonl(jokes, branch, file_sha)

print(f"{len(jokes)} Witze extrahiert.")
print(f"Datei erstellt: {OUTPUT}")
print(f"Verwendeter Branch: {branch}")
print(f"README-Blob-SHA: {file_sha}")

