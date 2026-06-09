#!/usr/bin/python3
print('Content-type: text/html; charset=utf-8\n')

import cgi, html
from datetime import datetime

SIGNS = [
    "Widder", "Stier", "Zwillinge", "Krebs", "Löwe", "Jungfrau",
    "Waage", "Skorpion", "Schütze", "Steinbock", "Wassermann", "Fische"
]

HOROSCOPES = {
    "Widder": [
        "Nutze deine Energie heute, um liegengebliebene Aufgaben zu beenden.",
        "Ein spontanes Gespräch könnte dir neue Perspektiven eröffnen.",
        "Deine Entschlossenheit zahlt sich heute aus – bleib dran!"
    ],
    "Stier": [
        "Gönn dir eine kleine Auszeit und genieße die schönen Dinge des Lebens.",
        "Stabilität bringt dir heute innere Ruhe. Vertraue auf deinen Instinkt.",
        "Ein finanzielles Thema entwickelt sich zu deinen Gunsten."
    ],
    "Zwillinge": [
        "Kommunikation ist heute dein Schlüssel zum Erfolg.",
        "Halte Augen und Ohren offen – eine überraschende Chance naht.",
        "Deine Neugier führt dich zu einem spannenden Kontakt."
    ],
    "Krebs": [
        "Nimm dir Zeit für Familie und Freunde, sie brauchen deine Fürsorge.",
        "Ein altes Gefühl kann heute aufbrechen – geh liebevoll damit um.",
        "Deine Intuition leitet dich sicher durch den Tag."
    ],
    "Löwe": [
        "Strahle und zeig, was in dir steckt – die Bühne gehört dir.",
        "Eine mutige Entscheidung bringt dich weiter als gedacht.",
        "Großzügigkeit zahlt sich doppelt aus."
    ],
    "Jungfrau": [
        "Struktur bringt dir heute Klarheit im Chaos.",
        "Dein analytischer Blick enttarnt ein verborgenes Detail.",
        "Plane lieber gründlich, statt dich in Kleinigkeiten zu verlieren."
    ],
    "Waage": [
        "Harmonie steht im Fokus – suche das Gespräch.",
        "Ein kreativer Impuls sorgt für Balance in deinem Alltag.",
        "Diplomatie bringt dich weiter als sture Argumente."
    ],
    "Skorpion": [
        "Vertrau auf deine Tiefe – du erkennst, worauf es ankommt.",
        "Ein Geheimnis lüftet sich, wenn du bereit bist, hinzusehen.",
        "Leidenschaft führt dich zu überraschenden Erkenntnissen."
    ],
    "Schütze": [
        "Freiheit ruft – plane ein kleines Abenteuer.",
        "Dein Optimismus ist heute ansteckend.",
        "Lernen und Entdecken bringen dir neue Horizonte."
    ],
    "Steinbock": [
        "Ausdauer zahlt sich heute besonders aus.",
        "Ein langfristiges Ziel rückt in greifbare Nähe.",
        "Geduld kombiniert mit Fleiß führt zum Erfolg."
    ],
    "Wassermann": [
        "Denke unkonventionell – eine verrückte Idee kann zünden.",
        "Teamarbeit macht dir heute besonders Spaß.",
        "Ein technisches Thema löst sich fast von selbst."
    ],
    "Fische": [
        "Lass deiner Fantasie freien Lauf.",
        "Ein Traum gibt dir einen wichtigen Hinweis.",
        "Empathie öffnet dir heute eine neue Tür."
    ]
}

GENDERS = {"männlich": "Lieber", "weiblich": "Liebe", "divers": "Liebe*r"}
REPO_URL = "https://github.com/jaahas/Tageshoroskop-Generator"

form = cgi.FieldStorage()
sign = html.escape(form.getfirst("sign", ""))
gender = html.escape(form.getfirst("gender", ""))
age = form.getfirst("age", "")

error = None
if sign not in SIGNS:
    error = "Ungültiges Sternzeichen."
elif gender not in GENDERS:
    error = "Ungültiges Geschlecht."
else:
    try:
        age = int(age)
        if age < 0 or age > 120:
            error = "Unrealistisches Alter."
    except (TypeError, ValueError):
        error = "Bitte gib dein Alter als Zahl an."

def daily_index():
    today = datetime.now().date()
    return (today.day + today.month) % 3

if error:
    print(f"""<!DOCTYPE html>
<html lang='de'>
<head>
    <meta charset='UTF-8'>
    <meta name='viewport' content='width=device-width, initial-scale=1.0'>
    <title>Tageshoroskop – Fehler</title>
    <link rel='stylesheet' href='../styles.css'>
</head>
<body>
    <span class='result error'>{error}</span>
    <footer class='repo-footer'>
        <p>
            <a href='{REPO_URL}'>Zum Git-Repository</a>
        </p>
    </footer>
</body>
</html>""")
    raise SystemExit

idx = daily_index()
message = HOROSCOPES[sign][idx]

print(f"""<!DOCTYPE html>
<html lang='de'>
<head>
    <meta charset='UTF-8'>
    <meta name='viewport' content='width=device-width, initial-scale=1.0'>
    <title>Tageshoroskop</title>
    <link rel='stylesheet' href='../styles.css'>
</head>
<body>
    <div class='horoscope-box'>
        <p class='result salutation'>{GENDERS[gender]} {sign}!</p>
        <p class='result' id='horoscope'>{message}</p>
        <p class='result age-hint'>Mit {age} Jahren stehen dir heute alle Wege offen.</p>
    </div>
    <footer class='repo-footer'>
        <p>
            <a href='{REPO_URL}'>Zum Git-Repository</a>
        </p>
    </footer>
</body>
</html>""")
