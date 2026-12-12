import ollama

model = "qwen2.5vl:3b"
prompt = """
Analysiere folgenden Text und erstelle
eine kurze Zusammenfassung:

Python ermöglicht die Automatisierung
von vielen alltäglichen Aufgaben.
"""

def change_model():
    models = ollama.list()
    print("Modell nicht verfügbar. Bitte wähle ein anderes Modell aus der Liste aus: ")
    print("Verfügbare Modelle:")
    for model in models.models:
        print(model.model)
    m = input()
    return m

try:
    response = ollama.generate(
        model=model,
        prompt=prompt
    )
except ollama.ResponseError as e:
    if e.status_code != 404:
        raise
    model = change_model()
    response = ollama.generate(
        model=model,
        prompt=prompt
    )

print("\nPrompt:")
print(prompt)
print("\nAntwort:")
print(response.response)
