# Kurz-Karussell 19.12.2026, 18:30 – Like-Job-Betrug per SMS (zu Video V8b). Text der echten SMS nachgebaut, kein Screenshot.
import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = os.path.join(BASE, "2026-12-19_abend_like-job")
os.makedirs(d, exist_ok=True)

folien = [
    {"type": "titel", "claim": "800 € am Tag fürs *Liken*? Das ist Betrug.", "sub": "So läuft die Like-Job-Masche. Und so erkennst du sie.", "pose": "lupe", "figSize": 240},
    {"type": "text", "kicker": "Die SMS", "h": "„Willkommen im *Team*!“", "body": [
        "Angeblich von einem großen Jobportal. Du sollst Shop-Videos auf TikTok liken und dafür 300 bis 800 Euro am Tag bekommen.",
        "Kontakt: eine private WhatsApp-Nummer."], "pose": "haende-ueber-kopf", "figSize": 220},
    {"type": "text", "kicker": "So läuft es", "h": "Erst *zahlen* sie dir was.", "body": [
        "Für die ersten Likes gibt es ein paar Euro. Das schafft Vertrauen.",
        "Dann heißt es: Für besser bezahlte Aufgaben musst du erst selbst Geld einzahlen. Und das ist weg."], "pose": "zeigt", "figSize": 220},
    {"type": "spickzettel", "h": "Urteil: *Horror*.\nAber leicht zu erkennen.", "skala": 90, "spalten": [
        {"titel": "Warnsignale", "punkte": ["Nie beworben", "Viel Geld für fast nichts", "Kontakt nur per WhatsApp", "„Nicht entgehen lassen“"]},
        {"titel": "Das tust du", "punkte": ["Nicht antworten", "Nummer blockieren", "Nie Geld einzahlen", "Schon gezahlt? Bank und Polizei"]}]},
    {"type": "abschluss", "h": "Echte Jobs\nzahlen dich.", "ergebnis": "Wer erst Geld von dir will, ist kein Arbeitgeber.",
     "cta": "*Schick das* an die Person, die gerade einen Nebenjob sucht.", "pose": "daumen-hoch", "figSize": 200},
]
json.dump({"serie": "Hype oder Horror? · Das Urteil", "linienStart": {"x": 96, "y": 1010}, "linienEnde": {"x1": 200, "x2": 700, "y": 1150}, "folien": folien},
          open(os.path.join(d, "spec.json"), "w"), ensure_ascii=False, indent=2)
print("ok")
