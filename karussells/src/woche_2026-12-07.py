# Folientexte für die Karussells 07.12.–13.12.2026. Erzeugt je Ordner eine spec.json.
import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START = {"x": 96, "y": 1010}
ENDE = {"x1": 200, "x2": 700, "y": 1150}

def spec(ordner, serie, folien, invers=False):
    d = os.path.join(BASE, ordner)
    os.makedirs(d, exist_ok=True)
    j = {"serie": serie, "linienStart": START, "linienEnde": ENDE, "folien": folien}
    if invers:
        j["invers"] = True
    json.dump(j, open(os.path.join(d, "spec.json"), "w"), ensure_ascii=False, indent=2)

def titel(claim, sub, pose="denkt"):
    return {"type": "titel", "claim": claim, "sub": sub, "pose": pose, "figSize": 240}

def text(kicker, h, body, pose=None):
    f = {"type": "text", "kicker": kicker, "h": h, "body": body}
    if pose:
        f.update(pose=pose, figSize=220)
    return f

def vn(kicker, h, vorher, nachher, ergebnis):
    return {"type": "vorher-nachher", "kicker": kicker, "h": h, "vorher": vorher, "nachher": nachher, "ergebnis": ergebnis}

def spick(h, spalten, fuss=None, skala=None):
    f = {"type": "spickzettel", "h": h, "spalten": [{"titel": t, "punkte": p} for t, p in spalten]}
    if fuss: f["fuss"] = fuss
    if skala is not None: f["skala"] = skala
    return f

def ende(h, ergebnis, cta):
    return {"type": "abschluss", "h": h, "ergebnis": ergebnis, "cta": cta, "pose": "daumen-hoch", "figSize": 200}

GR = "Guter Rat ist blond · Klingt blond. Ist klug."
HH = "Hype oder Horror? · Das Urteil"
CL = "Chaos-Labor · Laborprotokoll"
OF = "Ohne Filter · Klartext"

# Mo 07.12. (von Carmen auf 14.12. verschoben) – So wird deine KI ehrlich
spec("2026-12-07_chatgpt-ehrlich", GR, [
    titel("Warum sagt deine KI eigentlich immer *Ja*?", "Und wie du eine ehrliche Antwort bekommst.", "denkt"),
    text("Kennst du das?", "„Super Idee!“ Bei *jeder* Idee.", ["Du fragst, ob dein Angebot gut ist. Die KI findet es toll. Deine Kundin nicht.", "KI-Chats neigen dazu, dir zuzustimmen. Nett, aber nutzlos."], "haende-ueber-kopf"),
    text("Schritt 1", "Sag es *einmal* für immer.", ["In den Einstellungen gibt es ein Feld für eigene Anweisungen. Dort eintragen:", "„Sei ehrlich und kritisch. Widersprich mir, wenn ich falsch liege. Sag, wenn du etwas nicht weißt.“"]),
    text("Schritt 2", "Erst die *Schwächen*.", ["Im Chat: „Nenn mir drei Schwächen, bevor du etwas Gutes sagst.“", "So muss die KI suchen statt loben."], "zeigt"),
    text("Schritt 3", "Hol dir den *Skeptiker*.", ["„Welche Fragen würde eine skeptische Kundin stellen?“", "Die Antworten zeigen dir, wo dein Text noch wackelt."]),
    vn("Der Beweis", "Gleiche Frage. *Ehrliche* Antwort.",
       "Ist mein Angebot gut?",
       "*Nenn mir drei Schwächen* meines Angebots, bevor du etwas Gutes sagst. *Sei ehrlich.*",
       "Statt Applaus bekommst du drei Punkte, die du vor dem Abschicken verbessern kannst."),
    spick("Der *Ehrlich-Spickzettel*", [
        ("Einmal einstellen", ["„Sei ehrlich und kritisch.“", "„Widersprich mir.“", "„Sag, wenn du es nicht weißt.“"]),
        ("Im Chat fragen", ["„Drei Schwächen zuerst.“", "„Was würde ein Skeptiker fragen?“", "„Wie sicher bist du?“"]),
    ], "Wo die Einstellung liegt, ändert sich manchmal. Such nach „Personalisierung“."),
    ende("Weniger Applaus.\nMehr Klarheit.", "Eine ehrliche KI spart dir die peinliche Rückfrage.", "*Speicher dir das* und probier es heute bei deinem nächsten Text aus."),
])

# Di 08.12. – KI-Versprechen sind Marketing-Tricks (Haltung als Entwurf)
spec("2026-12-08_ki-versprechen", HH, [
    titel("Diese KI-Versprechen sind *Marketing*-Tricks.", "Ich erkenne sie, weil ich selbst Marketing mache.", "lupe"),
    text("Versprechen 1", "„In 5 Minuten zum *perfekten* Text.“", ["Was dran ist: Der erste Entwurf geht wirklich schnell.", "Was nicht: Perfekt wird er erst mit deinem Wissen. Plan die Zeit fürs Prüfen ein."]),
    text("Versprechen 2", "„Dieses Tool ersetzt dein ganzes *Team*.“", ["Was dran ist: Einzelne Aufgaben gehen schneller.", "Was nicht: Wer entscheidet, wer Verantwortung trägt, wer mit Kunden redet? Das macht kein Tool."], "zeigt"),
    text("Versprechen 3", "„*Geheime* Prompts, die niemand kennt.“", ["Was dran ist: Gute Prompts helfen.", "Was nicht: Geheim sind sie nicht. Gute Prompts sagen klar, was du willst. Das kannst du selbst."]),
    text("Woran du es erkennst", "Zeitdruck, *Superlative*, kein Beispiel.", ["„Nur heute“, „revolutionär“, „ohne Aufwand“ und nirgends ein echtes Ergebnis? Dann ist es Werbung, keine Anleitung."]),
    spick("Urteil: *Hype*.\nAber gut verpackt.", [
        ("Rote Flaggen", ["Zeitdruck", "Superlative", "Kein echtes Beispiel", "Geheimwissen gegen Geld"]),
        ("Grüne Flaggen", ["Zeigt Vorher und Nachher", "Nennt Grenzen", "Kostenlos ausprobierbar"]),
    ], skala=25),
    ende("Kein Trick.\nNur klare Worte.", "Wer weiß, wie Werbung funktioniert, fällt nicht drauf rein.", "Welches KI-Versprechen nervt dich am meisten? *Schreib's in die Kommentare.*"),
])

# Mi 09.12. – Wichteln unter 10 €
spec("2026-12-09_wichteln", GR, [
    titel("Wichteln im Büro? Das *10-Euro*-Geschenk in einer Minute.", "Ein Prompt, der nicht nach Notlösung aussieht.", "denkt"),
    text("Kennst du das?", "Du ziehst *Thomas aus der Buchhaltung*.", ["Du kennst ihn kaum. Budget: 10 Euro. Abgabe: morgen.", "Ergebnis meistens: Tasse. Wieder."], "haende-ueber-kopf"),
    text("Schritt 1", "Sammle *zwei* Beobachtungen.", ["Was steht auf seinem Schreibtisch? Worüber redet er in der Kaffeeküche?", "Zwei Kleinigkeiten reichen der KI."]),
    text("Schritt 2", "Der *Prompt*.", ["„Ich brauche ein Wichtelgeschenk für einen Kollegen, max. 10 €. Er trinkt Tee und fährt Rad. Gib mir 5 Ideen, die man im Supermarkt oder Drogeriemarkt bekommt, mit Begründung.“"], "zeigt"),
    text("Schritt 3", "Mach es *persönlich*.", ["„Schreib mir dazu einen witzigen Zweizeiler für die Karte.“", "Der Spruch macht aus 10 Euro ein Geschenk, über das gelacht wird."]),
    vn("Der Beweis", "Gleiches Budget. *Bessere* Idee.",
       "Wichtelgeschenk für Kollegen, 10 €",
       "Kollege, *trinkt Tee, fährt Rad*, max. 10 €, *aus dem Supermarkt*, 5 Ideen mit Begründung, *plus Zweizeiler*",
       "Statt Tasse: eine Idee, die zeigt, dass du hingeschaut hast."),
    spick("Der *Wichtel-Prompt*", [
        ("Rein damit", ["Zwei Beobachtungen", "Budget", "Wo kaufen", "Anzahl Ideen"]),
        ("Dazu", ["„Mit Begründung“", "„Plus Kartenspruch“", "„Keine Tassen“"]),
    ]),
    ende("Zehn Euro.\nNull Verlegenheit.", "Ein Geschenk, das nach Mühe aussieht und eine Minute gedauert hat.", "*Schick das* an die Person, die beim Wichteln immer zu spät dran ist."),
])

# Do 10.12. – Was Tech-Bros weglassen (Klartext, invers, Haltung als Entwurf)
spec("2026-12-10_tech-bros", OF, [
    titel("Tech-Bros erklären dir KI. Ich erklär dir, was sie *weglassen*.", "Klartext. Mit Respekt, aber ohne Filter.", "denkt"),
    text("Was fehlt 1", "Die Zeit fürs *Prüfen*.", ["„Fertig in 30 Sekunden.“ Klar. Plus die zehn Minuten, in denen du checkst, ob es stimmt. Die zeigt keiner."]),
    text("Was fehlt 2", "Wer *ohne* Englisch und Technik startet.", ["Viele Tutorials setzen voraus, dass du schon alles kannst. Die meisten Menschen fangen aber bei null an. Und das ist völlig okay."], "zeigt"),
    text("Was fehlt 3", "Was *schiefgeht*.", ["Gezeigt wird das perfekte Ergebnis. Nicht die fünf Versuche davor. Das macht anderen ein schlechtes Gefühl, wenn's bei ihnen nicht sofort klappt."]),
    ende("Hier gibt's\nbeides.", "Was funktioniert. Und was schiefgeht.", "Was fehlt dir in KI-Erklärungen am meisten? *Schreib's in die Kommentare.*"),
], invers=True)

# Fr 11.12. – 5 Sätze zum Sprechen statt Tippen
spec("2026-12-11_reden-statt-tippen", GR, [
    titel("5 Sätze, die du deiner KI *sagst*, statt zu tippen.", "Ab heute gibt es in ChatGPT nur noch einen Sprachmodus.", "zeigt"),
    text("Satz 1 · Im Auto", "„Plan mit mir die *Einkaufsliste*.“", ["„Für vier Leute, drei Abendessen, ich hab noch Nudeln und Tomaten.“"]),
    text("Satz 2 · Beim Spazieren", "„Mach daraus eine *Mail*.“", ["Einfach drauflos erzählen. Dann: „Mach daraus eine kurze, freundliche Mail an meine Kollegin.“"], "zeigt"),
    text("Satz 3 · Vor dem Gespräch", "„Spiel meinen *Chef*.“", ["„Ich will mehr Gehalt. Stell mir die schwierigen Fragen, die er stellen würde.“"]),
    text("Satz 4 · In der Küche", "„Was koche ich *daraus*?“", ["Zutaten aufzählen, Hände bleiben im Teig."]),
    text("Satz 5 · Immer am Anfang", "„Antworte *kurz*.“", ["Sonst redet die KI länger als du. Ein Satz zu Beginn spart viel Zuhören."], "daumen-hoch"),
    spick("Die *5 Sätze*", [
        ("Sag einfach", ["„Plan mit mir …“", "„Mach daraus eine Mail.“", "„Spiel meinen Chef.“", "„Was koche ich daraus?“", "„Antworte kurz.“"]),
        ("Gut zu wissen", ["Deine alten Chats bleiben", "Text-Chat bleibt wie er ist", "Funktionen vorher kurz testen"]),
    ], "Stand 11.12.2026, laut OpenAI."),
    ende("Hände frei.\nKopf frei.", "Eine Mail in einer Minute, ohne einen Buchstaben zu tippen.", "*Speicher dir das* und probier heute einen der Sätze aus."),
])

# Sa 12.12. – Weihnachtsessen planen
spec("2026-12-12_weihnachtsessen", GR, [
    titel("8 Gäste, ein Vegetarier, eine *Allergie*. Und du kochst.", "So plant die KI dein Weihnachtsessen.", "haende-ueber-kopf"),
    text("Schritt 1", "Erst die *Fakten*.", ["„Weihnachtsessen am 25.12. für 8 Personen. Eine isst vegetarisch, einer hat eine Nussallergie. Ich habe einen Backofen und zwei Stunden Zeit am Tag selbst.“"]),
    text("Schritt 2", "Das *Menü*.", ["„Schlag mir drei Menüs vor, bei denen alle dasselbe essen können, mit einer vegetarischen Hauptspeise, die keiner als Ersatz empfindet.“"], "zeigt"),
    text("Schritt 3", "Die *Einkaufsliste*.", ["„Mach mir eine Einkaufsliste, sortiert nach Supermarkt-Bereichen, und markier, was ich schon am 23. kaufen kann.“"]),
    text("Schritt 4", "Der *Zeitplan*.", ["„Rechne vom Essen um 18 Uhr rückwärts: Was mache ich wann? Was kann ich am Vortag vorbereiten?“"]),
    text("Wichtig", "Die Allergie prüfst *du*.", ["KI kann Zutaten übersehen. Lies jede Zutatenliste selbst und frag im Zweifel nach. Das gibst du nicht ab."], "denkt"),
    spick("Dein *Festtags-Plan*", [
        ("Prompts", ["1 · Fakten nennen", "2 · Drei Menüs", "3 · Einkaufsliste nach Bereichen", "4 · Zeitplan rückwärts"]),
        ("Immer dazu", ["Anzahl Gäste", "Ernährung und Allergien", "Geräte und Zeit", "Was schon da ist"]),
    ], "Allergien immer selbst gegenprüfen."),
    ende("Ein Menü.\nKein Chaos.", "Vom leeren Kopf zum fertigen Plan in zehn Minuten.", "*Speicher dir das* und schick es an die Person, die dieses Jahr Gastgeberin ist."),
])

# So 13.12. – Der Plätzchen-Prompt (Ergebnis-Folie wartet auf Carmens Experiment)
spec("2026-12-13_plaetzchen", CL, [
    titel("Plätzchen backen, ohne *einzukaufen*?", "Der Prompt aus meinem Laborprotokoll vom 3. Advent.", "denkt"),
    text("Die Idee", "Foto vom *Vorratsschrank*.", ["Statt Rezept suchen und einkaufen: Die KI schaut, was da ist, und schlägt vor, was daraus geht."]),
    text("Der Prompt", "Einmal *abtippen*.", ["„Hier ist ein Foto von meinem Vorratsschrank. Welche Plätzchen kann ich damit backen, ohne einzukaufen? Einfach, und Kinder sollen mitmachen können. Gib mir das Rezept mit Mengen.“"], "zeigt"),
    text("Der Check", "Fehlt doch was? *Frag nach*.", ["„Ich habe keine Eier. Was nehme ich stattdessen?“", "Die KI passt das Rezept an, statt dass du losrennst."]),
    text("Was schiefgehen kann", "Die KI *sieht* nicht alles.", ["Dosen ohne Etikett, Dinge im Hintergrund. Lies die Zutatenliste einmal gegen, bevor du anfängst."], "haende-ueber-kopf"),
    spick("Der *Plätzchen-Prompt*", [
        ("Rein damit", ["Foto vom Schrank", "„Ohne einzukaufen“", "„Einfach, mit Kindern“", "„Mit Mengen“"]),
        ("Danach", ["Zutaten gegenlesen", "Fehlt was? Nachfragen", "Backzeit im Blick behalten"]),
    ]),
    ende("Kein Einkauf.\nTrotzdem Plätzchen.", "[CARMEN: dein echtes Ergebnis aus dem Video, z. B. Zutaten, Minuten, Note]", "*Speicher dir den Prompt* für den nächsten Adventssonntag."),
])
print("ok")
