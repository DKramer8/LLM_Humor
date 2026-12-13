# **LLM Humor**


## **Projekt**

Das Projekt ist Teil der Studienleistung zur Übung *Closed vs. Open LLMs: Status quo* im WS 26/27.

Ziel ist es die Fähigkeit unterschiedlicher Sprachmodelle zu untersuchen, die Pointe in Flachwitzen zu verstehen. Dafür wird die Leistung mehrerer offener und lokal ausgeführter Modelle verglichen. Untersucht wird, ob die Modelle die Mehrdeutigkeit in Wortwitzen verstehen und erklären können.


## **Vorgehen**

1. Zusammenstellung des Witze Korpus
2. Definieren der Prompts und Evaluationskriterien
3. Automatisierte Durchführung der Prompts und Speichern der Antworten
4. Auswertung der Antworten


### **Witze Korpus**

Die analysierten Witze sind eine vielfältige Auswahl an Wort- bzw. Flachwitzen, deren Pointe meist in der Mehrdeutigkeit eines Wortes liegt. Teilweise basiert der Mehrdeutigkeit auf einer leicht variierenden Aussprache. Für das Verständnis mancher Witze kann außerdem kulturelles Hintergrundwissen notwendig sein. <br>
Da davon auszugehen ist, dass englisch sprachige Witze deutlich besser verstanden werden, ist zusätzlich geplant die Leistung der Modelle bei englischen Witzen zu untersuchen und mit der bei deutschen Witzen zu vergleichen.

Der Korpus an zu untersuchenden Witzen wurde aus folgendem GitHub-Repository aufgebaut: https://github.com/derphilipp/Flachwitze <br>
Und für eventuelle englisch-sprachige Witze: https://github.com/CrowdTruth/Short-Text-Corpus-For-Humor-Detection/tree/master 


### **Prompts**

Es werden verschiedene Prompts zu jedem Witz einzeln ausgeführt, jeweils ohne vorherigen Kontext. Die Kategorien sind: 

0. Ist es überhaupt ein Witz? (Ja/Nein)
1. **Erkennung:** Enthält der Witz eine Pointe? (Ja/Nein)
2. **Lokalisierung:** An welcher Stelle befindet sich die Pointe? (Kurze Textstelle oder Wort)
3. **Mehrdeutigkeit:** Welche unterschiedlichen Bedeutungen hat das Wort/Textstelle? (Auflistung der Bedeutungen)
4. **Erklärung:** Wie funktioniert der Wortwitz? (Relativ freie Antwort des LLMs)

Die Prompts werden ins Englische übersetzt und so erneut gestellt werden, um auch die Leistung je nach Sprache des Prompts vergleichen zu können.


### **Evaluation**

Um auswerten zu können, ob ein LLM einen Witz versteht bzw. die oben genannten Fragen richtig beantwortet, muss ein präzises Antwortschema definiert werden. Dadurch kann die Auswertung automatisiert geschehen. Prompt-Kaegorie 1 soll mit Ja/Nein beantwortet werden, was auch die Auswertung einfach macht. Kategorie 2 soll mit einer Textstelle oder einem einzelnen Wort aus dem Witz beantortet werden, was ebenfalls relativ einfach auszuwerten ist. Da die Kategorien 3 und 4 mit einem freien Text beantwortet werden müssen, muss hier noch eine gute Möglichkeit gefunden werden, große Antwortmengen analysieren zu können. Wahrscheinlich muss dies entweder händisch oder mit Hilfe eines weiteren LLMs geschehen.

Außerdem müssen die Witze vorher händisch annotiert werden, um die Korrektheit der LLM-Antworten an den annotierten Anworten messen zu können.


## **Projektstruktur und Ausführung**

Hier wird eine Erklärung stehen, welches Skript was macht


## **Modelle**

Die vorraussichtlichen Modelle, die verwendet und verglichen werden:

- Qwen
- Gpt-oss
- Mistral-small

Momentan noch unsicher, ob die Modelle lokal ausgeführt werden oder über kiconnect.nrw. Die lokalen Modelle, die klein genu sind, um nicht ewig zu dauern, können in bisherigen Tests eigentlich nie etwas mit den Witzen anfangen. Die großen über kiconnect.nrw hingegen schon. Es wird wahrscheinlich darauf hinauslaufen, dass für das hauptsächliche Projekt die Modelle über kiconnect.nrw genutzt werden und dann 1-2 kleine lokale Modelle, um die Performance anhand der Modellgröße vergleichen zu können.


## **Verwendete Technologien**

- Python
- Ollama
- ...