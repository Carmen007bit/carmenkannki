# Folientexte für 14.–20.12.2026: KI-Countdown (08:00), Karussells (12:30), Kurz-Karussells (18:30 an Tagen ohne Video).
# Erzeugt je Ordner eine spec.json.
import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START = {"x": 96, "y": 1010}
ENDE = {"x1": 200, "x2": 700, "y": 1150}

def spec(ordner, serie, folien, invers=False, linie=True):
    d = os.path.join(BASE, ordner)
    os.makedirs(d, exist_ok=True)
    j = {"serie": serie, "folien": folien}
    if linie:
        j.update(linienStart=START, linienEnde=ENDE)
    else:
        j["linie"] = [1240, 1240]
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
CD = "KI-Countdown · ein Prompt pro Tag"

# ---------- KI-Countdown 08:00 ----------
countdown = [
    ("2026-12-14", "10", "Danke an die *Erzieherin*.", "Schreib einen kurzen Dank an die Erzieherin meines Kindes, [Name]. Erwähne diesen Moment: [Moment]. Drei Sätze, herzlich, ohne Kitsch."),
    ("2026-12-15", "9", "Schön *verpacken* ohne Papier.", "Ich habe zu Hause [Material, z. B. Zeitung, Stoff, Schnur]. Gib mir drei Ideen, Geschenke hübsch zu verpacken, ohne Geschenkpapier zu kaufen."),
    ("2026-12-16", "8", "*Smalltalk* bei der Feier.", "Ich gehe zur Weihnachtsfeier von [Firma/Verein] und kenne kaum jemanden. Gib mir 5 Fragen für den Smalltalk, die nicht nach Wetter klingen."),
    ("2026-12-17", "7", "Die *Übergabe* vor dem Urlaub.", "Ich bin ab [Datum] im Urlaub. Mach aus diesen offenen Aufgaben eine Übergabe für meine Vertretung, kurz und mit Ansprechpartnern: [Liste]."),
    ("2026-12-18", "6", "*Spiele* für die ganze Familie.", "Wir sind an Weihnachten [Anzahl] Leute zwischen [Alter] und [Alter] Jahren. Schlag mir 3 Spiele ohne Material vor, bei denen alle mitmachen können."),
    ("2026-12-19", "5", "Der *Feiertags*-Einkauf.", "Wir sind über die Feiertage [Anzahl] Personen und essen [Mahlzeiten]. Mach mir eine Einkaufsliste bis zum 27., sortiert nach Supermarkt-Bereichen."),
    ("2026-12-20", "4", "Der *Karten*-Text in zwei Sätzen.", "Schreib mir einen Kartentext für [Person]. Uns verbindet: [Erinnerung]. Zwei Sätze, persönlich, mit einem kleinen Augenzwinkern."),
]
for datum, zahl, h, prompt in countdown:
    spec(f"{datum}_countdown", CD, [{"type": "countdown", "zahl": zahl, "h": h, "prompt": prompt,
                                     "fuss": "Platzhalter in [Klammern] ersetzen. *Speicher dir das* für später.",
                                     "bild": "assets/carmen-comic.png", "bildBreite": 430}], linie=False)

# ---------- Karussells 12:30 ----------

# Mo 14.12. – Abwesenheitsnotiz
spec("2026-12-14_abwesenheitsnotiz", GR, [
    titel("Die Abwesenheitsnotiz, die *nicht* peinlich ist.", "Drei Prompts, und du bist in fünf Minuten raus.", "denkt"),
    text("Kennst du das?", "„Ich bin *derzeit* nicht im Büro …“", ["Steif, zu lang, und am Ende weiß trotzdem keiner, wen er stattdessen fragen soll.", "Die Notiz liest jeder, der dir schreibt. Sie darf nach dir klingen."], "haende-ueber-kopf"),
    text("Schritt 1", "Die *Fakten* rein.", ["„Ich bin vom [Datum] bis [Datum] im Urlaub. Vertretung: [Name, Mail]. Dringend nur: [Thema].“", "Mehr braucht die KI nicht."]),
    text("Schritt 2", "Den *Ton* festlegen.", ["„Schreib daraus eine Abwesenheitsnotiz, maximal vier Sätze, freundlich und locker, aber nicht albern. Kein ‚derzeit‘, kein ‚umgehend‘.“"], "zeigt"),
    text("Schritt 3", "*Zwei* Versionen.", ["„Mach eine Version für Kunden und eine kürzere für Kolleginnen und Kollegen.“", "Viele Mailprogramme können intern und extern unterschiedlich antworten."]),
    vn("Der Beweis", "Gleiche Infos. *Bessere* Notiz.",
       "Schreib eine Abwesenheitsnotiz.",
       "Urlaub *[Datum] bis [Datum]*, Vertretung *[Name]*, dringend nur *[Thema]*, *max. vier Sätze*, freundlich, *ohne Floskeln*",
       "Eine Notiz, die in zehn Sekunden gelesen ist und keine Rückfragen auslöst."),
    spick("Der *Urlaubs*-Spickzettel", [
        ("Rein damit", ["Zeitraum", "Vertretung mit Kontakt", "Was dringend ist", "Wann du antwortest"]),
        ("Raus damit", ["„derzeit“, „umgehend“", "Private Handynummer", "Wo du Urlaub machst"]),
    ], "Den Text einmal selbst lesen, dann einschalten."),
    ende("Laptop zu.\nKopf frei.", "Fünf Minuten Arbeit, null Rückfragen im Urlaub.", "*Speicher dir das* für deinen letzten Arbeitstag vor Weihnachten."),
])

# Di 15.12. – Fotos nach Inhalt finden
spec("2026-12-15_fotos-finden", GR, [
    titel("Fotos nach *Inhalt* finden statt scrollen.", "Dein Handy kann das längst. Du musst nur wissen, wie.", "lupe"),
    text("Kennst du das?", "Das *eine* Foto. Irgendwo.", ["Tausende Bilder, und du scrollst seit zehn Minuten nach dem Foto vom Sommerfest.", "Dabei erkennt deine Fotos-App, was auf den Bildern ist."], "haende-ueber-kopf"),
    text("Schritt 1", "Such nach dem, was du *siehst*.", ["Tipp in die Suche der Fotos-App einfach: „Hund“, „Schnee“, „Strand“, „Torte“.", "Das geht auf dem iPhone und in Google Fotos."]),
    text("Schritt 2", "*Kombinieren*.", ["„Hund Schnee“ oder „Geburtstag 2025“.", "Ort und Jahr grenzen die Suche weiter ein."], "zeigt"),
    text("Schritt 3", "Nach *Text* auf Fotos suchen.", ["Du hast das WLAN-Passwort oder eine Rechnung fotografiert? Such nach einem Wort, das darauf steht.", "Die App liest Text auf Bildern mit."]),
    text("Schritt 4", "Jetzt ein *Album* anlegen.", ["Bevor an Weihnachten hunderte neue Fotos dazukommen: ein Album „Weihnachten 2026“ anlegen und gleich dort sammeln."]),
    spick("Der *Such*-Spickzettel", [
        ("Such nach", ["Dingen: „Torte“", "Orten: „Hamburg“", "Jahren: „2025“", "Text: „WLAN“"]),
        ("Danach", ["Album für Weihnachten", "Screenshots aussortieren", "Doppelte löschen"]),
    ], "Funktionen unterscheiden sich je nach Handy und Version."),
    ende("Nicht scrollen.\nSuchen.", "Das Foto in zehn Sekunden statt zehn Minuten.", "*Speicher dir das* und probier es gleich mit deinem ältesten Foto."),
])

# Mi 16.12. – Paket-SMS: 3 Checks
spec("2026-12-16_paket-sms", HH, [
    titel("Diese Paket-SMS ist *fehlerfrei*. Und trotzdem fake.", "3 Checks in 10 Sekunden.", "lupe"),
    text("Die Gefahr", "Rechtschreibfehler waren *gestern*.", ["Betrüger schreiben ihre SMS heute mit KI: perfektes Deutsch, freundlicher Ton, passende Sendungsnummer.", "Im Dezember wartet jeder auf ein Paket. Genau darauf setzen sie."], "haende-ueber-kopf"),
    text("Check 1", "*Nie* auf den Link.", ["Sendungsnummer selbst in die App oder auf die Seite des Paketdienstes tippen.", "Ist dort nichts offen, ist die SMS fake."]),
    text("Check 2", "Geld per Link? *Nein*.", ["Zoll, Nachporto, „kleine Gebühr“: Bezahl nie über einen Link aus einer SMS.", "Wenn wirklich etwas offen ist, siehst du es in der offiziellen App."], "zeigt"),
    text("Check 3", "Schau auf den *Absender*.", ["Eine ganz normale Handynummer? Warnsignal.", "Im Zweifel gilt immer Check 1."]),
    spick("Urteil: *Horror*.\nAber leicht zu durchschauen.", [
        ("Warnsignale", ["Link in der SMS", "Kleine Gebühr", "Zeitdruck", "Handynummer als Absender"]),
        ("Das tust du", ["Nicht klicken", "Selbst in der App prüfen", "SMS löschen", "Bei der Bundesnetzagentur melden"]),
    ], skala=75),
    ende("Erst prüfen.\nDann freuen.", "Drei Checks, zehn Sekunden, kein Schaden.", "*Schick das* an alle, die gerade auf Geschenke warten."),
])

# Do 17.12. – So prüfst du jede KI-Antwort in 60 Sekunden (Anleitung, keine Ich-Story)
spec("2026-12-17_ki-antwort-pruefen", CL, [
    titel("So prüfst du jede KI-Antwort in *60 Sekunden*.", "Weil sie auch dann sicher klingt, wenn sie falsch liegt.", "lupe"),
    text("Das Problem", "Die KI klingt *immer* überzeugt.", ["Ob die Antwort stimmt oder erfunden ist: Der Ton ist derselbe.", "Deshalb gehört ein kurzer Check zu jeder wichtigen Antwort."], "haende-ueber-kopf"),
    text("Sekunde 0–15", "Frag nach der *Quelle*.", ["„Woher hast du das? Gib mir den Link.“", "Kein Link oder ein Link, der ins Leere führt? Dann ist Vorsicht angesagt."]),
    text("Sekunde 15–30", "Frag, wie *sicher* sie ist.", ["„Wie sicher bist du, und welcher Teil könnte falsch sein?“", "Gute Antworten nennen dann selbst die wackligen Stellen."], "zeigt"),
    text("Sekunde 30–45", "Prüf *eine* Zahl selbst.", ["Nimm die wichtigste Zahl, das Datum oder den Namen und such kurz selbst danach.", "Stimmt die Stichprobe nicht, stimmt der Rest oft auch nicht."]),
    text("Sekunde 45–60", "Frag eine *zweite* KI.", ["Dieselbe Frage an ein anderes Tool, zum Beispiel Gemini, Claude oder ChatGPT.", "Widersprechen sich die beiden, schaust du genauer hin."]),
    spick("Der *60-Sekunden*-Check", [
        ("Fragen", ["„Woher hast du das?“", "„Wie sicher bist du?“", "„Was könnte falsch sein?“"]),
        ("Selbst tun", ["Eine Zahl prüfen", "Zweite KI fragen", "Bei Geld, Gesundheit, Recht: Fachleute"]),
    ]),
    ende("Eine Minute.\nKein Reinfall.", "Aus „klingt gut“ wird „stimmt“.", "*Speicher dir das* für die nächste Antwort, die zu gut klingt."),
])

# Fr 18.12. – Kinderfotos in KI-Bildtools
spec("2026-12-18_kinderfotos", HH, [
    titel("Kinderfotos in KI-Bildtools: was du *nicht* hochladen solltest.", "Gerade jetzt, wo alle Weihnachtsbilder basteln.", "lupe"),
    text("Der Trend", "Dein Kind als *Weihnachtself*.", ["Foto hochladen, KI macht ein süßes Bild draus. Verständlich, dass das gerade alle ausprobieren.", "Nur: Das Foto ist dann auf fremden Servern."], "haende-ueber-kopf"),
    text("Nicht hochladen 1", "Gesicht *plus* Name.", ["Ein klares Gesicht zusammen mit Vorname, Schule oder Wohnort: Diese Kombination gibst du nicht aus der Hand."]),
    text("Nicht hochladen 2", "Bade- und *Schlaf*fotos.", ["Alles, wo dein Kind wenig anhat oder schläft, gehört weder in KI-Tools noch ins Netz."], "zeigt"),
    text("Nicht hochladen 3", "Logos und *Orte*.", ["Kita-Shirt, Vereinstrikot, Straßenschild im Hintergrund. Solche Details verraten mehr, als du denkst."]),
    text("Die Alternative", "*Beschreiben* statt hochladen.", ["„Ein Mädchen, 6 Jahre, blonde Zöpfe, roter Pulli, als Weihnachtself.“", "Das Bild wird trotzdem schön. Und es ist keins von deinem Kind."]),
    spick("Urteil: Eher *Horror*.\nMit einfacher Lösung.", [
        ("Lass weg", ["Gesicht plus Name", "Bade- und Schlaffotos", "Logos, Schilder, Orte"]),
        ("Mach stattdessen", ["Kind beschreiben", "Von hinten fotografieren", "Einstellungen zum Training prüfen"]),
    ], skala=70),
    ende("Schöne Bilder.\nSicheres Kind.", "Ein Weihnachtsbild ganz ohne echtes Kinderfoto.", "*Schick das* in deine Eltern-Gruppe, bevor das nächste Elfenbild entsteht."),
])

# Sa 19.12. – Mein KI-Jahr: 3 Dinge (wartet auf Carmens Inhalte, wird nicht hochgeladen)
spec("2026-12-19_mein-ki-jahr", CL, [
    titel("Mein KI-Jahr: 3 Dinge, die ich *nicht mehr* selbst mache.", "Und eins, das ich nie abgebe.", "denkt"),
    text("Ding 1", "[CARMEN: Aufgabe 1]", ["[CARMEN: Wie hast du das früher gemacht, wie heute, mit welchem Tool?]", "[CARMEN: Was spart es dir, Minuten oder Nerven?]"]),
    text("Ding 2", "[CARMEN: Aufgabe 2]", ["[CARMEN: früher, heute, Tool]", "[CARMEN: Ersparnis]"], "zeigt"),
    text("Ding 3", "[CARMEN: Aufgabe 3]", ["[CARMEN: früher, heute, Tool]", "[CARMEN: Ersparnis]"]),
    text("Das gebe ich nie ab", "[CARMEN: was?]", ["[CARMEN: warum?]"], "denkt"),
    ende("Weniger Kleinkram.\nMehr Kopf.", "[CARMEN: Zahl, z. B. Stunden pro Woche]", "Was gibst du an die KI ab? *Schreib's in die Kommentare.*"),
])

# So 20.12. – Der Weihnachtsgeschichten-Prompt (zu V10)
spec("2026-12-20_weihnachtsgeschichte", GR, [
    titel("Das persönlichste Geschenk? Eine *Geschichte*.", "Der Prompt für eine Weihnachtsgeschichte, in der sie die Heldin ist.", "denkt"),
    text("Die Idee", "Ein Geschenk, das es nur *einmal* gibt.", ["Für Mama, Oma oder die beste Freundin: eine Weihnachtsgeschichte, in der sie die Hauptrolle spielt.", "Zwanzig Minuten Arbeit. Kein Gutschein."]),
    text("Schritt 1", "Drei echte *Erinnerungen*.", ["Ein lustiger Moment, eine Eigenart, etwas, das nur ihr zwei wisst.", "Ohne Adressen, ohne Gesundheitsdaten. Gefühl reicht."], "zeigt"),
    text("Schritt 2", "Der *Prompt*.", ["„Schreib aus diesen Erinnerungen eine Weihnachtsgeschichte, vier Minuten zum Vorlesen. [Name] ist die Heldin. Warm, mit einem lustigen Moment, ohne Kitsch: [Erinnerungen].“"]),
    text("Schritt 3", "Mach sie zu *deiner*.", ["„Kürzer.“ „Weniger Schnee, mehr Humor.“ „Benutz ihren Spitznamen.“", "Lies sie laut. Was nicht nach dir klingt, fliegt raus."]),
    spick("Der *Geschichten*-Prompt", [
        ("Rein damit", ["Drei Erinnerungen", "Name oder Spitzname", "Länge zum Vorlesen", "„Ohne Kitsch“"]),
        ("Danach", ["Laut vorlesen", "Kürzen und anpassen", "Ausdrucken, Schleife drum"]),
    ], "Private Details bleiben draußen."),
    ende("Kein Gutschein.\nEine Geschichte.", "Ein Geschenk aus zwanzig Minuten, das garantiert niemand doppelt hat.", "*Speicher dir das* für das Geschenk, das noch fehlt."),
])

# ---------- Kurz-Karussells 18:30 (Tage ohne Video) ----------

# Di 15.12. – Klartext (Haltung als Entwurf, Carmen prüft)
spec("2026-12-15_abend_tool-fomo", OF, [
    titel("Du musst nicht jedes neue *KI-Tool* kennen.", "Klartext gegen den Tool-Stress.", "denkt"),
    text("Das Gefühl", "Jede Woche *100* neue Tools.", ["Und überall heißt es: Wer das nicht nutzt, ist abgehängt.", "Stimmt nicht."]),
    text("Was wirklich zählt", "*Ein* Tool gut kennen.", ["Wer eine KI richtig gut bedienen kann, schafft mehr als jemand, der zwanzig nur angetestet hat."], "zeigt"),
    text("Und dann", "Neue Tools für *Aufgaben*.", ["Nicht „Was gibt es Neues?“, sondern „Was will ich erledigen?“ Dann suchst du das passende Tool. Nicht umgekehrt."]),
    ende("Weniger Tools.\nMehr Ergebnis.", "Ein Tool, das du beherrschst, schlägt zehn, die du nur kennst.", "Wie viele KI-Tools nutzt du wirklich? *Schreib's in die Kommentare.*"),
], invers=True)

# Do 17.12. – Guter Rat: Termin aus der Mail
spec("2026-12-17_abend_termin", GR, [
    titel("Aus der Einladung wird in 10 Sekunden ein *Termin*.", "Weihnachtsfeier, Elternabend, Familienessen.", "zeigt"),
    text("So geht's", "Kopier die *Einladung* rein.", ["Mail, WhatsApp-Nachricht oder Foto vom Aushang. Alles rein in den Chat."]),
    text("Der Prompt", "„Mach daraus einen *Termin*.“", ["„Gib mir Titel, Datum, Uhrzeit, Ort und was ich mitbringen muss. Und schlag mir eine Erinnerung vor.“"], "zeigt"),
    text("Wichtig", "Datum und Uhrzeit *gegenlesen*.", ["Die KI verwechselt gern Wochentage oder rechnet das Jahr falsch. Ein kurzer Blick, dann eintragen."], "denkt"),
    ende("Nichts mehr\nverpassen.", "Alle Infos auf einen Blick statt in fünf Nachrichten.", "*Speicher dir das* für die nächste Einladung."),
])

# Sa 19.12. – Hype oder Horror: Fake-Gewinnspiele
spec("2026-12-19_abend_gewinnspiel", HH, [
    titel("Du hast *gewonnen*? Vorsicht vor Fake-Gewinnspielen.", "Im Advent haben sie Hochsaison.", "lupe"),
    text("Die Masche", "Echtes Logo, *falscher* Account.", ["Ein Account, der aussieht wie die Marke, schreibt dir: „Glückwunsch, du hast gewonnen!“ Bilder und Texte macht die KI in Minuten."], "haende-ueber-kopf"),
    text("Check 1", "Schau auf den *Namen*.", ["Ein Punkt zu viel, ein Buchstabe vertauscht, kaum Beiträge? Das ist nicht die echte Marke."]),
    text("Check 2", "Gewinn gegen *Daten*? Nein.", ["Wer für einen Gewinn deine Kartendaten, ein Passwort oder eine „Versandgebühr“ will, betrügt dich."], "zeigt"),
    ende("Urteil: Horror.\nAber du erkennst es.", "Zwei Checks, und der Gewinn bleibt, wo er hingehört: nirgends.", "*Schick das* an die Person, die bei jedem Adventsgewinnspiel mitmacht."),
])
print("ok")
