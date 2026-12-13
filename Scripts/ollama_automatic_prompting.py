import ollama

# -------------------------------------------------------------
# -------------------------------------------------------------
# Globals
# -------------------------------------------------------------
# -------------------------------------------------------------

model = "qwen2.5vl:7b"
prompt = """
Analysiere diesen deutschen Witz.

1. Gibt es ein Wortspiel?
2. Welches Wort oder welcher Ausdruck ist entscheidend?
3. Welche unterschiedlichen Bedeutungen hat dieser Ausdruck?
4. Wie hängen diese Bedeutungen mit der Pointe zusammen?

Witz:
Egal wie "dicht" du bist, Goethe war Dichter.
"""


# -------------------------------------------------------------
# -------------------------------------------------------------
# Functions
# -------------------------------------------------------------
# -------------------------------------------------------------

def change_model() -> str:
    '''
    A list of available models is printed to the console, and the user is prompted to select one of these models which is then returned.
    '''

    models = ollama.list()
    print("Modell nicht verfügbar. Bitte wähle ein anderes Modell aus der Liste aus: ")
    print("Verfügbare Modelle:")

    for model in models.models:
        print(model.model)

    m = input()
    if m not in [model.model for model in models.models]:
        raise ValueError(f"Unbekannte Modellauswahl: {m}")
    
    return m

def print_response(response) -> None:
    '''
    Prints the prompt and the response from the model to the console.
    '''

    print("\nPrompt:")
    print(prompt)
    print("\nAntwort:")
    print(response.response)

# -------------------------------------------------------------
# -------------------------------------------------------------
# Main
# -------------------------------------------------------------
# -------------------------------------------------------------

try:
    response = ollama.generate(
        model=model,
        prompt=prompt
    )

    print_response(response)

except ollama.ResponseError as e:
    if e.status_code != 404:
        raise

    model = change_model()
    response = ollama.generate(
        model=model,
        prompt=prompt
    )

    print_response(response)