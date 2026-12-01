# Vorstellungs-Karussell „Carmen kann KI“
import json, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = os.path.join(BASE, "2026-11-30_vorstellung"); os.makedirs(d, exist_ok=True)
folien = [
  {"type": "titel", "claim": "Hi, ich bin *Carmen*.\nBlond auf dem Kopf, klar im Kopf.", "sub": "Und ich zeig dir KI für Job und Alltag.", "pose": "daumen-hoch", "figSize": 240},
  {"type": "text", "kicker": "Kennst du das?", "h": "Alle reden über KI. Und du denkst: *Ist das was für mich?*", "body": ["Zu technisch, zu viel Englisch, zu viele Tools. Und trotzdem das Gefühl, den Anschluss zu verpassen."], "pose": "haende-ueber-kopf", "figSize": 220},
  {"type": "text", "kicker": "Was du hier bekommst", "h": "KI, die du *morgen* benutzen kannst.", "body": ["Einfach erklärt, ohne Fachchinesisch.", "Jeder Tipp endet mit einem Ergebnis, das du nachmachen kannst."], "pose": "zeigt", "figSize": 220},
  {"type": "text", "kicker": "Mein Versprechen", "h": "Blond, aber nicht *doof*.", "body": ["Der Witz geht gegen das Klischee, nie gegen dich.", "Am Ende steht immer ein Beweis: eine Zahl, eine fertige Lösung, ein Prompt zum Abtippen."]},
  {"type": "spickzettel", "h": "Meine *vier* Serien", "spalten": [
     {"titel": "Lernen", "punkte": ["Guter Rat ist blond: KI für Job und Alltag", "Hype oder Horror?: Mythen, Warnungen, Betrug"]},
     {"titel": "Dabei sein", "punkte": ["Chaos-Labor: wie ich wirklich mit KI arbeite, auch wenn's schiefgeht", "Ohne Filter: meine Meinung"]}]},
  {"type": "text", "kicker": "Für wen?", "h": "Für dich, wenn du *neugierig* bist.", "body": ["Du willst KI im Job oder zu Hause nutzen, ohne Technikstudium.", "Einsteigerin, Selbstständige oder Angestellte."], "pose": "denkt", "figSize": 220},
  {"type": "abschluss", "h": "Folg mir für KI,\ndie du verstehst.", "ergebnis": "Jede Woche Tipps, die du sofort ausprobieren kannst.", "cta": "Und du: Wofür würdest du KI *am liebsten* nutzen? Schreib's mir in die Kommentare.", "pose": "daumen-hoch", "figSize": 200},
]
json.dump({"serie": "Carmen kann KI · Hallo", "linienStart": {"x": 96, "y": 1010}, "linienEnde": {"x1": 200, "x2": 700, "y": 1150}, "folien": folien}, open(os.path.join(d, "spec.json"), "w"), ensure_ascii=False, indent=2)
