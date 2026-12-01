# KI-Countdown 01.–06.12.2026 (Einzelbilder mit Comic-Carmen)
import json, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CD = "KI-Countdown · ein Prompt pro Tag"
tage = [
    ("2026-12-01", "23", "Noch kein *Adventskalender*?", "Ich will für [Person, Alter] einen Adventskalender mit 24 kleinen Ideen machen, die nichts kosten. Interessen: [Hobbys]. Gib mir eine Liste von Tag 1 bis 24."),
    ("2026-12-02", "22", "Der *Bestell*-Fahrplan.", "Hier ist meine Geschenkeliste: [Liste]. Sortier sie: Was muss ich online bestellen und bis wann, was bekomme ich im Laden um die Ecke?"),
    ("2026-12-03", "21", "Die Rede für die *Weihnachtsfeier*.", "Ich soll bei der Weihnachtsfeier kurz was sagen. Eine Minute, locker, ohne Kitsch. Erwähne [Highlight des Jahres] und danke [wem]."),
    ("2026-12-04", "20", "Freundlich *Nein* sagen.", "Formulier eine freundliche Absage für [Einladung/Anfrage]. Ohne Ausrede, ohne schlechtes Gewissen, zwei Sätze."),
    ("2026-12-05", "19", "Der *Nikolaus*-Stiefel.", "Gib mir 5 Ideen für den Nikolausstiefel für [Alter], unter 5 € pro Stück, und keine Süßigkeiten."),
    ("2026-12-06", "18", "Die *Nikolaus*-Geschichte.", "Schreib eine Nikolaus-Geschichte zum Vorlesen, drei Minuten. Hauptfigur: [Vorname], [Alter]. Das hat [Vorname] dieses Jahr toll gemacht: [..]."),
]
for datum, zahl, h, prompt in tage:
    d = os.path.join(BASE, f"{datum}_countdown"); os.makedirs(d, exist_ok=True)
    json.dump({"serie": CD, "linie": [1240, 1240], "folien": [{"type": "countdown", "zahl": zahl, "h": h, "prompt": prompt,
        "fuss": "Platzhalter in [Klammern] ersetzen. *Speicher dir das* für später.", "bild": "assets/carmen-comic.png", "bildBreite": 430}]},
        open(os.path.join(d, "spec.json"), "w"), ensure_ascii=False, indent=2)
print("ok")
