# KI-Countdown (Einzelbilder, 08:00) und Kurz-Karussells (18:30) für 07.–13.12.2026
import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START = {"x": 96, "y": 1010}
ENDE = {"x1": 200, "x2": 700, "y": 1150}

def spec(ordner, serie, folien, linie=True):
    d = os.path.join(BASE, ordner); os.makedirs(d, exist_ok=True)
    j = {"serie": serie, "folien": folien}
    if linie:
        j.update(linienStart=START, linienEnde=ENDE)
    else:
        j["linie"] = [1240, 1240]
    json.dump(j, open(os.path.join(d, "spec.json"), "w"), ensure_ascii=False, indent=2)

CD = "KI-Countdown · ein Prompt pro Tag"
countdown = [
    ("2026-12-07", "17", "Der *Wunschzettel*-Retter.", "Mein Kind wünscht sich [Wunsch]. Welche günstigeren Alternativen machen genauso viel Spaß? Gib mir 5 Ideen unter [Betrag] €."),
    ("2026-12-08", "16", "Der *Termin*-Entwirrer.", "Hier sind meine Termine bis Weihnachten: [Liste]. Wo wird es eng, und was kann ich streichen oder zusammenlegen?"),
    ("2026-12-09", "15", "Der Gruß an deine *Kunden*.", "Schreib einen Jahresgruß an meine Kunden. Drei Sätze, ohne Floskeln, erwähne unser gemeinsames Projekt [Projekt]."),
    ("2026-12-10", "14", "Das *Geschenk*-Budget.", "Ich habe [Betrag] € für [Anzahl] Personen. Verteil das fair und schlag für jede Person eine Idee vor: [Personen mit je einem Hobby]."),
    ("2026-12-11", "13", "Die *Pack*-Liste.", "Wir fahren über Weihnachten [Tage] Tage zu [wem], mit [Kind/Hund/…]. Mach mir eine Packliste, sortiert nach Zimmern."),
    ("2026-12-12", "12", "Die *Reste*-Küche.", "Ich habe übrig: [Zutaten]. Was koche ich daraus in 20 Minuten? Zwei Ideen, eine davon ohne Herd."),
    ("2026-12-13", "11", "Gelassen am *Familien*-Tisch.", "An Weihnachten kommt bestimmt wieder [Thema] auf. Gib mir drei freundliche Sätze, mit denen ich das Gespräch ruhig umlenke."),
]
for datum, zahl, h, prompt in countdown:
    spec(f"{datum}_countdown", CD, [{"type": "countdown", "zahl": zahl, "h": h, "prompt": prompt,
                                     "fuss": "Platzhalter in [Klammern] ersetzen. *Speicher dir das* für später.", "bild": "assets/carmen-comic.png", "bildBreite": 430}], linie=False)

def titel(claim, sub, pose="denkt"):
    return {"type": "titel", "claim": claim, "sub": sub, "pose": pose, "figSize": 240}
def text(kicker, h, body, pose=None):
    f = {"type": "text", "kicker": kicker, "h": h, "body": body}
    if pose: f.update(pose=pose, figSize=220)
    return f
def ende(h, ergebnis, cta):
    return {"type": "abschluss", "h": h, "ergebnis": ergebnis, "cta": cta, "pose": "daumen-hoch", "figSize": 200}

# Do 10.12., 18:30 – Kurz-Karussell Hype oder Horror
spec("2026-12-10_abend_aktuell", "Hype oder Horror? · Das Urteil", [
    titel("Weiß deine KI, was *heute* passiert ist?", "Nicht immer. Und das ist wichtig.", "lupe"),
    text("Was dran ist", "Mit *Websuche* schon.", ["Wenn die KI im Netz sucht, kann sie Aktuelles finden. Dann zeigt sie meistens Quellen an."]),
    text("Was nicht dran ist", "Ohne Websuche *rät* sie.", ["Dann antwortet sie aus ihrem Trainingswissen. Das kann Monate alt sein und klingt trotzdem sicher."], "zeigt"),
    text("Was du tust", "Frag nach der *Quelle*.", ["„Woher weißt du das? Gib mir den Link.“ Kein Link, kein Datum? Dann selbst nachschauen."]),
    ende("Urteil: halb Hype,\nhalb Horror.", "Mit Quelle top, ohne Quelle Vorsicht.", "*Schick das* an die Person, die ihre KI nach den Nachrichten fragt."),
])

# Sa 12.12., 18:30 – Kurz-Karussell Guter Rat
spec("2026-12-12_abend_zettel", "Guter Rat ist blond · Klingt blond. Ist klug.", [
    titel("Foto statt *abtippen*.", "Zettel, Rezept, Kassenbon: Die KI macht eine Liste draus.", "zeigt"),
    text("So geht's", "Fotografier den *Zettel*.", ["Handschriftliche Einkaufsliste, Omas Rezept, ein Aushang. Foto rein in den Chat."]),
    text("Der Prompt", "„Mach daraus eine *Liste*.“", ["„Schreib den Text auf dem Foto ab und mach eine sortierte Liste daraus. Markier, was du nicht lesen konntest.“"], "zeigt"),
    text("Wichtig", "Keine *Ausweise*, keine Kontoauszüge.", ["Private Dokumente mit Nummern oder Daten anderer Leute gehören nicht in den Chat."], "denkt"),
    ende("Abtippen war\ngestern.", "Aus fünf Minuten Tippen werden zehn Sekunden.", "*Speicher dir das* für die nächste Einkaufsliste."),
])
print("ok")
