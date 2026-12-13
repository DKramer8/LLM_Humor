import http.client
import json

# -------------------------------------------------------------
# -------------------------------------------------------------
# Globals
# -------------------------------------------------------------
# -------------------------------------------------------------

model = "qwen3-8-27b"
prompt = """
Analysiere diesen deutschen Witz.

1. Gibt es ein Wortspiel?
2. Welches Wort oder welcher Ausdruck ist entscheidend?
3. Welche unterschiedlichen Bedeutungen hat dieser Ausdruck?
4. Wie hängen diese Bedeutungen mit der Pointe zusammen?

Witz:
Egal wie "dicht" du bist, Goethe war Dichter.
"""

conn = http.client.HTTPSConnection("chat.kiconnect.nrw")
api_key = input("Please enter your API key: ")
headers = {
  "Content-Type": "application/json",
  "Authorization": f"Bearer {api_key}"
}


# -------------------------------------------------------------
# -------------------------------------------------------------
# Functions
# -------------------------------------------------------------
# -------------------------------------------------------------

def change_model() -> str:
    '''
    Prints the available model IDs and returns the user's selection.
    '''

    conn.request(
        "GET",
        "/api/v1/models",
        headers=headers,
    )

    response = conn.getresponse()
    models_response = json.loads(response.read().decode("utf-8"))
    model_ids = [item["id"] for item in models_response["data"]]

    print("Modell nicht verfügbar. Bitte wähle ein anderes Modell aus der Liste aus: ")
    print("Verfügbare Modelle:")
    for model_id in model_ids:
        print(model_id)

    m = input().strip()
    if m not in model_ids:
        raise ValueError(f"Unbekannte Modellauswahl: {m}")

    return m

def print_response(response_data) -> None:
    '''
    Prints the prompt and the response from the model to the console.
    '''

    print("\nPrompt:")
    print(prompt)
    print("\nAntwort:")
    print(response_data["choices"][0]["message"]["content"])


# -------------------------------------------------------------
# -------------------------------------------------------------
# Main
# -------------------------------------------------------------
# -------------------------------------------------------------

try:
    payload = json.dumps({
    "model": model,
    "messages": [
        {
        "role": "user",
        "content": prompt
        }
    ]
    })    

    conn.request(
        "POST",
        "/api/v1/chat/completions",
        body=payload,
        headers=headers,
    )

    response = conn.getresponse()
    response_data = json.loads(response.read().decode("utf-8"))

    error = response_data.get("error")
    if isinstance(error, dict) and error.get("code") == "model_not_found":
        model = change_model()

        payload = json.dumps({
            "model": model,
            "messages": [
                {
                "role": "user",
                "content": prompt
                }
            ]
            })
        
        conn.request(
            "POST",
            "/api/v1/chat/completions",
            body=payload,
            headers=headers,
        )

        response = conn.getresponse()
        response_data = json.loads(response.read().decode("utf-8"))
        error = response_data.get("error")

    if error:
        raise RuntimeError(f"API error: {error}")

    print_response(response_data)

finally:
    conn.close()
