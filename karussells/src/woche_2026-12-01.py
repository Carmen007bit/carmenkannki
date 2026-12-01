# Folientexte für die Karussells 01.12.–06.12.2026. Erzeugt je Ordner eine spec.json.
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

# Di 01.12. – Geschenke-Prompt
spec("2026-12-01_geschenke", GR, [
    titel("Der Geschenke-Prompt, der nicht nur *Socken* vorschlägt.", "Warum die KI dir Langweiliges vorschlägt und wie du das änderst.", "denkt"),
    text("Kennst du das?", "„Geschenkidee für meine Schwester?“", ["Und die KI antwortet: Kerze, Schal, Gutschein.", "Nicht weil sie doof ist. Sondern weil sie deine Schwester *nicht kennt*."], "haende-ueber-kopf"),
    text("Schritt 1", "Erzähl von der *Person*, nicht vom Anlass.", ["Was macht sie am Wochenende? Worüber regt sie sich auf? Was hat sie zuletzt begeistert?", "Drei echte Details schlagen jede Altersangabe."]),
    text("Schritt 2", "Setz *Grenzen*.", ["Budget, was sie schon hat, was du auf keinen Fall willst.", "„Keine Deko, keine Gutscheine, höchstens 40 Euro.“"]),
    text("Schritt 3", "Lass dich *fragen*.", ["Schreib dazu: „Stell mir erst drei Fragen, bevor du Vorschläge machst.“", "So holt die KI sich, was ihr fehlt, statt zu raten."], "zeigt"),
    {"type": "vorher-nachher", "kicker": "Der Beweis", "h": "Gleiche KI. *Andere* Ideen.",
     "vorher": "Geschenkidee für meine Schwester, 35.",
     "nachher": "Meine Schwester *wandert jedes Wochenende*, *hasst Kram*, trinkt morgens Tee auf dem Balkon. Max. 40 €, keine Deko. *Stell mir erst drei Fragen.*",
     "ergebnis": "Statt Schal und Kerze bekommst du Ideen, die zu ihr passen."},
    spick("Der *Geschenke-Prompt*", [
        ("Rein damit", ["Drei Details aus ihrem Alltag", "Was sie schon hat", "Budget", "Was du nicht willst"]),
        ("Dazu sagen", ["„Stell mir erst drei Fragen.“", "„Gib mir fünf Ideen mit Begründung.“", "„Keine Gutscheine.“"]),
    ], "Vorschläge immer selbst prüfen: Preis, Verfügbarkeit, Händler."),
    ende("Blonde Frage.\nPersönliches Geschenk.", "Fünf Ideen, die nach dir klingen, nicht nach Kaufhaus.", "*Speicher dir den Prompt* für später und schick ihn an die Person, die noch keine Geschenkidee hat."),
])

# Di 01.12. – Fachwissen (Klartext, invers)
spec("2026-12-01_fachwissen", OF, [
    titel("Nein, KI macht nicht alles. Dein *Fachwissen* wird wichtiger.", "Klartext zu einer Angst, die gerade viele haben.", "denkt"),
    text("Die Angst", "„Bald macht das eh die KI.“", ["Viele glauben, KI-Kenntnisse werden Pflicht. Und fragen sich, was ihr eigenes Können dann noch wert ist."]),
    text("Mein Klartext", "KI weiß viel. Sie weiß *nicht*, was stimmt.", ["Sie schreibt in Sekunden etwas, das richtig klingt. Ob es richtig ist, erkennt nur jemand, der sich auskennt.", "Das bist du."], "zeigt"),
    text("Was das heißt", "Wer sich auskennt, holt *mehr* raus.", ["Bessere Fragen, schnellere Kontrolle, klarere Entscheidungen. KI macht gute Leute schneller, nicht überflüssig."]),
    ende("Dein Wissen ist\nder Filter.", "KI liefert den Entwurf. Du entscheidest, was taugt.", "Und du: Wo hat dein Fachwissen die KI schon mal *korrigiert*? Schreib's in die Kommentare."),
], invers=True)

# Mi 02.12. – KI-Stimme und Familien-Codewort
spec("2026-12-02_familien-codewort", HH, [
    titel("Vorsicht: Das klang wie deine *Schwester*. War sie aber nicht.", "Wie KI-Stimmen am Telefon betrügen und was dich schützt.", "lupe"),
    text("So läuft's", "Ein Anruf. Eine *vertraute* Stimme. Ein Notfall.", ["Unfall, Polizei, Kaution. Bitte schnell Geld überweisen.", "Die Stimme haben Betrüger mit KI nachgebaut. Oft reichen dafür kurze Sprachaufnahmen aus dem Netz."], "haende-ueber-kopf"),
    text("Schutz 1", "Vereinbart ein *Familien-Codewort*.", ["Ein Wort, das nur ihr kennt und nirgends online steht.", "Wer anruft und Geld will, muss es nennen."]),
    text("Schutz 2", "*Auflegen* und zurückrufen.", ["Unter der Nummer, die du gespeichert hast. Nicht unter der, die gerade angerufen hat.", "Echte Angehörige verstehen das."], "zeigt"),
    text("Schutz 3", "Druck ist das *Warnsignal*.", ["„Sofort“, „sag keinem was“, „nur heute“: So reden Betrüger, keine Familie.", "Stell eine Frage, die nur die echte Person beantworten kann."]),
    spick("Urteil: *Horror*.\nAber du bist vorbereitet.", [
        ("Heute erledigen", ["Codewort festlegen", "Eltern und Großeltern einweihen", "Wichtige Nummern speichern"]),
        ("Im Ernstfall", ["Auflegen", "Selbst zurückrufen", "Codewort abfragen", "Nie unter Druck zahlen"]),
    ], "Im Zweifel: Polizei unter 110 anrufen.", skala=88),
    ende("Ein Wort.\nKein Schaden.", "Das Codewort kostet dich fünf Minuten am Küchentisch.", "Schick das deiner *Familie* und legt heute noch euer Codewort fest."),
])

# Mi 02.12. – Weihnachtskarten (Guter Rat)
spec("2026-12-02_weihnachtskarten", GR, [
    titel("Deine Weihnachtskarte klingt nach *KI*? Muss nicht.", "Drei Regeln, damit die KI schreibt wie du.", "denkt"),
    text("Kennst du das?", "„In dieser *besinnlichen* Zeit“", ["Klingt nett. Klingt nach allen. Und jeder merkt: Das hat die KI geschrieben."], "haende-ueber-kopf"),
    text("Regel 1", "Gib ihr *einen* echten Moment.", ["Das gemeinsame Konzert, der verbrannte Kuchen, das Projekt, das ihr gerettet habt.", "Ein konkreter Moment macht aus Floskeln einen Gruß."]),
    text("Regel 2", "Sag, wie *du* klingst.", ["„Locker, ein bisschen frech, höchstens vier Sätze, ohne Reim.“", "Je genauer der Ton, desto weniger musst du nachbessern."], "zeigt"),
    text("Regel 3", "*Streich* die Floskeln.", ["„Besinnlich“, „Zauber der Weihnacht“, „ein Jahr voller Momente“: raus damit.", "Schreib dazu: „Keine typischen Weihnachtsfloskeln.“"]),
    {"type": "vorher-nachher", "kicker": "Der Beweis", "h": "Gleiche Karte. *Deine* Stimme.",
     "vorher": "Schreib eine Weihnachtskarte für meine Kollegin.",
     "nachher": "Karte für Kollegin Jana. Wir haben im Mai *zusammen die Messe gerettet*. Locker, *vier Sätze*, *keine Weihnachtsfloskeln*.",
     "ergebnis": "Ein Gruß, bei dem Jana sofort weiß, dass er nur für sie ist."},
    spick("Der *Karten-Prompt*", [
        ("Rein damit", ["Name und Beziehung", "Ein echter Moment", "Dein Ton", "Länge"]),
        ("Dazu sagen", ["„Keine Weihnachtsfloskeln.“", "„Ohne Reim.“", "„Gib mir drei Varianten.“"]),
    ], "Am Ende laut vorlesen. Klingt es nach dir, passt es."),
    ende("Blonde Frage.\nPersönliche Karte.", "Zehn Karten in einer Stunde, und jede klingt nach dir.", "Schick das an die Person, die noch *30 Karten* vor sich hat."),
])

# Do 03.12. – Geheime ChatGPT-Codes
spec("2026-12-03_chatgpt-codes", HH, [
    titel("Alle posten geheime ChatGPT-*Codes*. Was steckt dahinter?", "/ELI5, /TLDR, /CHECKLIST: das Urteil.", "lupe"),
    text("Die Behauptung", "„Mit diesen Codes schaltest du *geheime* Funktionen frei.“", ["Klingt nach Insiderwissen. Und wird gerade überall geteilt."]),
    text("Was dran ist", "Die Codes *funktionieren* oft.", ["/ELI5 heißt „explain like I'm five“. Die Abkürzung ist im Netz so verbreitet, dass ChatGPT sie meistens versteht.", "Also kommt eine einfache Erklärung raus."], "zeigt"),
    text("Was nicht dran ist", "Geheim ist daran *nichts*.", ["Es sind keine eingebauten Befehle, sondern ganz normaler Text. ChatGPT errät, was du meinst.", "Manchmal liegt es dabei daneben."]),
    {"type": "vorher-nachher", "kicker": "Besser so", "h": "Sag es einfach *aus*.",
     "vorher": "/ELI5 Inflation",
     "nachher": "Erklär mir Inflation *so, dass ich es meiner Nichte (12) erklären kann*. *Höchstens fünf Sätze*, mit einem Beispiel aus dem Supermarkt.",
     "ergebnis": "Klare Worte statt Code: Du bekommst genau das, was du brauchst."},
    spick("Urteil: *Hype*.\nHarmlos, aber kein Geheimnis.", [
        ("Statt Code", ["/ELI5 → „Erklär es einfach“", "/TLDR → „Fass es in 3 Sätzen“", "/CHECKLIST → „Mach eine Checkliste“"]),
        ("Besser dazu", ["Für wen ist es?", "Wie lang?", "Welches Format?"]),
    ], skala=18),
    ende("Kein Geheimcode.\nNur klare Worte.", "Wer sagt, was er will, braucht keine Tricks.", "Schick das an die Person, die gerade *Codes sammelt*."),
])

# Do 03.12. – ChatGPT-Stimme ab 11.12.
spec("2026-12-03_chatgpt-stimme", GR, [
    titel("Du redest mit ChatGPT? Ab 11. Dezember klingt es *anders*.", "Was sich ändert und was du jetzt tun kannst.", "denkt"),
    text("Was passiert", "Zwei Sprachmodi *verschwinden*.", ["OpenAI stellt die bisherigen Sprachmodi „Standard“ und „Advanced Voice“ am 11. Dezember ein.", "Danach sprichst du automatisch mit dem neuen Modus GPT-Live."]),
    text("Was bleibt", "Deine Chats sind *nicht* weg.", ["Alte Gespräche bleiben im Verlauf. Du kannst sie per Text oder Stimme weiterführen."], "zeigt"),
    text("Was du jetzt tust", "Probier GPT-Live *vorher* aus.", ["Nicht erst, wenn du es im Auto brauchst. Teste es einmal mit einer echten Aufgabe: Einkaufsliste, Mail diktieren, Termin planen."]),
    text("Mein Tipp", "Sag ihm, wie du *redest*.", ["„Antworte kurz, ich höre im Auto zu.“ Oder: „Frag nach, wenn ich nuschle.“", "Ein Satz am Anfang spart viele Wiederholungen."]),
    spick("Dein *Plan* für den 11.12.", [
        ("Bis dahin", ["GPT-Live einmal testen", "Eine echte Aufgabe probieren", "Ton und Länge sagen"]),
        ("Gut zu wissen", ["Verlauf bleibt erhalten", "Umstellung passiert automatisch", "Text-Chat ändert sich nicht"]),
    ], "Stand 29.11.2026, laut OpenAI."),
    ende("Kein Grund\nzur Panik.", "Zehn Minuten testen, und am 11. Dezember läuft alles.", "Schick das an die Person, die *jeden Morgen* mit ChatGPT redet."),
])

# Fr 04.12. – Dashboard mit drei Prompts (Chaos-Labor als Anleitung)
spec("2026-12-04_dashboard", CL, [
    titel("Ein Marketing-*Dashboard* mit drei Prompts.", "Ohne Excel-Kenntnisse. Ohne Tool-Abo.", "denkt"),
    text("Das Problem", "Zahlen *überall*, Überblick nirgends.", ["Instagram hier, Newsletter da, Website woanders. Und am Monatsende fragst du dich: Was hat eigentlich funktioniert?"], "haende-ueber-kopf"),
    text("Prompt 1 · Aufräumen", "„Mach daraus *eine* Tabelle.“", ["Exportierte Zahlen reinkopieren und schreiben: „Fasse diese Daten in einer Tabelle zusammen: Datum, Kanal, Reichweite, Klicks.“"]),
    text("Prompt 2 · Auswählen", "„Welche *drei* Zahlen zählen?“", ["„Mein Ziel ist [Ziel]. Welche drei Kennzahlen zeigen, ob ich es erreiche? Rechne sie für jeden Monat aus.“"], "zeigt"),
    text("Prompt 3 · Zeigen", "„Mach ein *Dashboard* daraus.“", ["„Stell die drei Kennzahlen als Diagramme dar und schreib darunter in zwei Sätzen, was auffällt.“"]),
    text("Was schiefgehen kann", "KI rechnet *nicht* immer richtig.", ["Prüf zwei, drei Werte selbst nach. Wenn etwas komisch aussieht: „Zeig mir, wie du das berechnet hast.“"]),
    spick("Die *drei* Prompts", [
        ("Prompt", ["1 · „Fasse die Daten in einer Tabelle zusammen.“", "2 · „Welche 3 Kennzahlen zeigen mein Ziel?“", "3 · „Stell sie als Diagramme dar.“"]),
        ("Dazu", ["Eigene Zahlen nutzen", "Ziel nennen", "Stichproben prüfen"]),
    ], "Keine Kundendaten reinkopieren, nur Kennzahlen."),
    ende("Drei Prompts.\nEin Überblick.", "Monatsbericht in 15 Minuten statt an einem halben Tag.", "*Speicher dir die Prompts* für später und schick sie an die Person, die den Monatsbericht macht."),
])

# Fr 04.12. – Promi-Geldanlage
spec("2026-12-04_promi-geldanlage", HH, [
    titel("Promi empfiehlt Geldanlage? Das ist *KI*.", "Wie gefälschte Werbung funktioniert und wie du sie erkennst.", "lupe"),
    text("Die Masche", "Bekanntes Gesicht. *Unglaubliche* Rendite.", ["Ein Video oder Artikel, in dem ein Promi von seiner Geldanlage schwärmt. Gesicht und Stimme sind mit KI gefälscht.", "Polizei und Verbraucherzentralen warnen gerade davor."], "haende-ueber-kopf"),
    text("Warnsignal 1", "*Promis* verkaufen keine Geldanlagen.", ["Schon gar nicht über Werbeanzeigen auf Social Media. Taucht ein bekanntes Gesicht mit Rendite-Versprechen auf: Betrug."]),
    text("Warnsignal 2", "*Zu gut*, um wahr zu sein.", ["Hohe Gewinne ohne Risiko, „nur noch heute“, angebliche Aktien bekannter KI-Firmen vor dem Börsengang.", "Genau so klingen die Fallen."], "zeigt"),
    text("Der Check", "Frag die *BaFin*.", ["In der Unternehmensdatenbank der Finanzaufsicht siehst du, ob ein Anbieter zugelassen ist. Die BaFin veröffentlicht auch Warnungen vor unerlaubten Anbietern."]),
    spick("Urteil: *Horror*.\nAber durchschaubar.", [
        ("Prüfen", ["Ist der Anbieter bei der BaFin?", "Gibt es ein echtes Impressum?", "Steht der Promi wirklich dahinter?"]),
        ("Finger weg", ["Rendite ohne Risiko", "Zeitdruck", "Zahlung in Krypto", "Kontakt nur per WhatsApp"]),
    ], "Schon gezahlt? Sofort Bank und Polizei informieren.", skala=90),
    ende("Kein Promi.\nKein Geld weg.", "Ein Check bei der BaFin dauert zwei Minuten.", "Schick das an die Person, die gerade *in Aktien* einsteigen will."),
])

# Sa 05.12. – 5 Prompts für den Dezember
spec("2026-12-05_dezember-prompts", GR, [
    titel("5 Prompts, die dir den *Dezember* retten.", "Für alle, deren Kalender jetzt schon voll ist.", "haende-ueber-kopf"),
    text("Prompt 1 · Essen", "Der *Wochenplan*.", ["„Plane Abendessen für 5 Tage, 4 Personen, max. 30 Minuten, ein Kind isst kein Gemüse. Mit Einkaufsliste nach Supermarkt-Bereichen.“"]),
    text("Prompt 2 · Termine", "Das *Chaos* sortieren.", ["„Hier sind meine Termine bis Weihnachten. Zeig mir, wo es eng wird, und schlag vor, was ich verschieben kann.“"], "zeigt"),
    text("Prompt 3 · Geschenke", "Die *Liste* mit Budget.", ["„Ich habe 300 € für 8 Personen. Verteile das Budget und mach eine Liste, wem ich was schenke und bis wann ich es bestellen muss.“"]),
    text("Prompt 4 · Grüße", "Die *Karten*.", ["„Schreib einen kurzen Weihnachtsgruß an [Name]. Unser Moment dieses Jahr: [Moment]. Locker, keine Floskeln.“"]),
    text("Prompt 5 · Ruhe", "Der *Notfallplan*.", ["„Ich bin im Dezember überlastet. Hilf mir, drei Dinge zu finden, die ich dieses Jahr einfach weglasse.“"], "daumen-hoch"),
    spick("Die *5 Prompts*", [
        ("Prompt", ["1 · Essensplan + Einkaufsliste", "2 · Termine sortieren", "3 · Geschenke-Budget", "4 · Weihnachtsgrüße", "5 · Was weglassen?"]),
        ("Immer dazu", ["Personen und Budget", "Zeitrahmen", "Was du nicht willst"]),
    ]),
    ende("Fünf Prompts.\nEin ruhigerer Dezember.", "Weniger planen, mehr Glühwein.", "Speicher dir das und schick es an die Person, die *Weihnachten organisiert*."),
])

# Sa 05.12. – KI heimlich im Job (Klartext, invers)
spec("2026-12-05_ki-heimlich", OF, [
    titel("Jede Zweite nutzt KI *heimlich* im Job. Und jetzt?", "Klartext zur Schatten-KI.", "denkt"),
    text("Die Zahl", "Fast *jede/r Zweite* fragt nicht.", ["Laut einer Umfrage unter Büroangestellten nutzt fast die Hälfte KI-Tools ohne Freigabe der Führungskraft."]),
    text("Mein Klartext", "Nicht die KI ist das Problem. Das *Heimliche* ist es.", ["Wer heimlich arbeitet, fragt nicht nach Datenschutz, teilt keine guten Tricks und steht allein da, wenn etwas schiefgeht."], "zeigt"),
    text("Was hilft", "Offen *fragen*.", ["Sag deiner Führungskraft, wofür du KI nutzt und was es bringt. Die meisten Firmen regeln das lieber, als es zu verbieten."]),
    ende("Raus aus\nder Grauzone.", "Offen nutzen heißt: besser nutzen.", "Und bei dir: Darfst du KI im Job *offiziell* nutzen? Ja, nein, keine Ahnung? Schreib's in die Kommentare."),
], invers=True)

# So 06.12. – Kind lernt mit ChatGPT
spec("2026-12-06_kind-lernt", GR, [
    titel("So lernt dein Kind mit ChatGPT, statt *abzuschreiben*.", "Drei Einstellungen für Eltern, die keine Lust auf Verbote haben.", "denkt"),
    text("Kennst du das?", "Hausaufgaben in *drei* Minuten fertig.", ["Verdächtig schnell. Und am nächsten Tag weiß dein Kind nichts mehr davon."], "haende-ueber-kopf"),
    text("Schritt 1", "Keine Lösung, sondern *Fragen*.", ["Prompt: „Gib mir nicht die Lösung. Stell mir Fragen, bis ich selbst draufkomme.“"]),
    text("Schritt 2", "Erklären *lassen*.", ["„Ich erkläre dir jetzt, wie Photosynthese funktioniert. Sag mir, was fehlt oder falsch ist.“", "Wer erklärt, lernt doppelt."], "zeigt"),
    text("Schritt 3", "Der *Spickzettel* zum Schluss.", ["„Mach mir aus dem Thema einen Spickzettel mit den fünf wichtigsten Punkten und drei Quizfragen.“"]),
    {"type": "vorher-nachher", "kicker": "Der Beweis", "h": "Gleiche Aufgabe. *Echtes* Lernen.",
     "vorher": "Löse Aufgabe 3: 3x + 5 = 20",
     "nachher": "*Gib mir nicht die Lösung.* Stell mir Fragen, bis ich Aufgabe 3 selbst löse: 3x + 5 = 20",
     "ergebnis": "Gleiche Zeit am Handy, aber diesmal bleibt etwas hängen."},
    spick("Die *Lern-Prompts*", [
        ("Prompt", ["„Gib mir nicht die Lösung.“", "„Sag mir, was an meiner Erklärung fehlt.“", "„Mach mir einen Spickzettel mit Quiz.“"]),
        ("Für Eltern", ["Gemeinsam ausprobieren", "Altersgrenzen der Tools prüfen", "Ergebnisse nachfragen"]),
    ]),
    ende("Abschreiben war gestern.", "KI als Nachhilfe, die nie die Geduld verliert.", "Speicher dir das und schick es an *Eltern* mit Schulkind."),
])

# So 06.12. – KI dreht sich im Kreis (Chaos-Labor als Anleitung)
spec("2026-12-06_ki-kreis", CL, [
    titel("Die KI dreht sich im *Kreis*. Daran erkennst du's.", "Und so kommst du wieder raus.", "haende-ueber-kopf"),
    text("Zeichen 1", "Sie *entschuldigt* sich ständig.", ["„Du hast recht, hier ist die korrigierte Version.“ Und die ist wieder falsch."]),
    text("Zeichen 2", "Der alte Fehler ist *wieder* da.", ["Du korrigierst A, sie macht B kaputt. Du korrigierst B, A ist zurück."], "denkt"),
    text("Zeichen 3", "Die Antworten werden *länger*, nicht besser.", ["Mehr Text, mehr Erklärungen, aber das eigentliche Problem bleibt."]),
    text("Der Ausweg", "Neuer Chat mit *Zusammenfassung*.", ["Lass dir sagen: „Fasse zusammen, was wir bisher wissen und was nicht funktioniert.“ Das kopierst du in einen neuen Chat."], "zeigt"),
    text("Noch besser", "Frag, was ihr *fehlt*.", ["„Welche Information brauchst du, um das richtig zu lösen?“ Oft fehlt nur ein Beispiel."]),
    spick("Raus aus der *Schleife*", [
        ("Erkennen", ["Ständige Entschuldigungen", "Alte Fehler kommen zurück", "Länger statt besser"]),
        ("Lösen", ["Zusammenfassen lassen", "Neuer Chat", "Beispiel geben", "Fragen, was fehlt"]),
    ]),
    ende("Kein Kreis mehr.", "Ein neuer Chat spart dir oft eine halbe Stunde Frust.", "Schick das an die Person, die gerade *zum zehnten Mal* „Nein, das stimmt nicht“ tippt."),
])
print("ok")
