# huurwoning-monitor
Een eenvoudig terminalprogramma dat de relevante gegevens van huurwoningen en de bezichtigingen in een SQLite-database bijhoudt, met overzichtelijke csv-rapporten als output.

Ik zoek zelf een huurwoning, en zo hou ik bij welke woningen ik al gezien heb en hoe ver ik ermee sta.

## Wat het programma kan
Via een menu in de terminal kan je:
1. alle woningen tonen, van goedkoop naar duur
2. een woning toevoegen
3. de status van een woning wijzigen (interesse, bezocht of afgewezen)
4. een bezichtiging toevoegen, met datum en notitie
5. de bezichtigingen van een woning tonen
6. een csv-rapport maken met alle woningen onder een maximumprijs (rapport.csv)

## Installatie
Clone de repo en ga in de map:
```
git clone https://github.com/Swipetune/huurwoning-monitor.git
cd huurwoning-monitor
```
Maak een virtuele omgeving en activeer ze:
```
python3 -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
```
Installeer de packages:
```
pip install -r requirements.txt
```
De requirements.txt is leeg. Het programma gebruikt enkel modules die standaard bij Python zitten (sqlite3, csv en datetime).

## Instellingen
settings.py zit niet in de repo (staat in .gitignore). Maak het aan door het voorbeeld te kopiëren:
```
cp settings_voorbeeld.py settings.py    # Windows: copy settings_voorbeeld.py settings.py
```
Er staat één instelling in, het pad naar de database:
```
DB_PAD = "huurwoningen.db"
```
Het pad vertrekt vanuit de hoofdmap van het project. Gebruik / in het pad, ook op Windows.

## Database
De voorbeelddatabase huurwoningen.db zit bij mijn inzending op Toledo. Zet die in de hoofdmap van het project.

Je kan ook zelf een database met voorbeeldgegevens maken:
```
python voorbeelddata.py
```
Doe dit maar één keer, anders staan de voorbeelden er dubbel in.
Is er nog geen database, dan maakt het programma bij het starten zelf lege tabellen aan.

Er zijn 2 tabellen:
- woningen: id, adres, prijs, m2, status
- bezichtigingen: id, woning_id, datum, notitie (woning_id is de id van de woning in de tabel woningen)

## Starten
Altijd vanuit de hoofdmap van het project:
```
python main.py
```

## Opbouw
- main.py: het startpunt
- domein: de klassen Woning en Bezichtiging
- data: alle SQL
- rapport: het csv-rapport
- ui: het menu en de vragen aan de gebruiker
