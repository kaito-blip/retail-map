# Appenzell (AI), Folgelauf 14.12.2026

Die Stadt wurde schon am 08.11.2026 bearbeitet. Heute lief deshalb nur Schritt 4 (Eigentümer) für die 126 offenen Adressen.

**Strassen** (unverändert): Hauptgasse, Marktgasse, Engelgasse, Poststrasse, Landsgemeindeplatz, Postplatz (der Postplatz hat amtlich keine Adressen).
**Adressen:** 127. **Neue Mieter:** 0 (heute nicht gesucht).

## Eigentümer

**Registerabgleich** (`register_abgleich.py --schreiben`): 0 neue Treffer, Hauptgasse 11 (UBS AST KIS) bestätigt. Das Skript bricht im Nachtlauf ab, weil es die Parzellen-CSVs in ~/Downloads liest. Ich habe es darum mit einem leeren Parzellenordner gestartet (nur SEED-Adressen). Es wurden keine CSVs nachgeführt.

**Neue Hauptquelle: publizierte Handänderungen des Kantons.** Das Grundbuch- und Erbschaftsamt AI veröffentlicht jedes Quartal alle Handänderungen als PDF, mit Veräusserer, Erwerber, Parzellennummer und Objekt samt Strasse. Online sind alle Quartale vom 3. Quartal 2016 bis zum 3. Quartal 2026 (41 PDFs). Ich habe sie alle heruntergeladen, mit pdftotext gelesen und über die Strassennamen ausgewertet. Die Parzellennummern habe ich mit den Parzellen im SEED abgeglichen. Eingetragen habe ich jeweils den letzten Erwerber. Daraus kommen **37 neue Eigentümer**:

| Adresse | Eigentümer | Typ | seit |
|---|---|---|---|
| Hauptgasse 1 | Zihlmann Thomas | Privatperson | 20.08.2026 (zwei ½-Anteile) |
| Hauptgasse 2, Marktgasse 4, 8a, 10b, 10c, 10d (Parz. 64) | Katholische Kirchgemeinde Appenzell | Öffentliche Hand | 04.07.1958 |
| Hauptgasse 3 | Ulmann-Bucher Thomas | Privatperson | 26.11.2018 |
| Hauptgasse 10 | Broch-Klarer Eveline | Privatperson | 22.12.2025 |
| Hauptgasse 12 | Hermann Brander AG (CHE-406.351.167) | Immobilien-AG/Firma | 09.07.2024 |
| Hauptgasse 18 (Kybun) | Hilderstone Holding AG (CHE-113.536.055) | Immobilien-AG/Firma | 11.07.2024 |
| Hauptgasse 19 (Parfumerie Stefani) | Manser Gabriela | Privatperson | 20.12.2024 |
| Hauptgasse 22, 22a | Mercuwa AG (CHE-100.908.555) | Immobilien-AG/Firma | 26.02.2026 |
| Hauptgasse 33 | Drechslerei Keller GmbH (CHE-444.199.848) | Eigennutzer | 30.04.2019 |
| Hauptgasse 36 (dogsland) | Oertle Jakob | Privatperson | 12.06.2025 |
| Hauptgasse 38 | Verein Appenzellerland Tourismus AI (CHE-107.549.227) | Immobilien-AG/Firma (Verein) | 06.01.2023 |
| Hauptgasse 45 | Fuster-Räss Josef und Luzia (je ½) | Privatperson | 02.07.2018 |
| Hauptgasse 50 | Wittenauer Immobilien AG (CHE-106.525.425) | Immobilien-AG/Firma | 23.12.2021 |
| Hauptgasse 52 | Wyss-Weder Ulrich | Privatperson | 06.05.2022 |
| Hauptgasse 54, 56 (Goldener) | Wittenauer Immobilien AG | Immobilien-AG/Firma | 01.12.2017 |
| Landsgemeindeplatz 5 | GAP Immo AG (CHE-254.672.070, Gais) | Immobilien-AG/Firma | 13.07.2016 |
| Marktgasse 3 (Stielwerk) | Bruder-Koch Andreas und Bruder Niklaus (je ½) | Privatperson | 11.05.2023 |
| Marktgasse 5 | Knechtle Immobilien AG (CHE-171.227.405) | Immobilien-AG/Firma | 08.06.2021 |
| Marktgasse 6 (Rot Tor Apotheke) | Koller Huus AG (CHE-101.252.243) | Immobilien-AG/Firma | 03.03.2020 |
| Marktgasse 7 (Hotel Traube) | Traube AG (CHE-109.466.405) | Eigennutzer | 19.08.2021 |
| Marktgasse 9 | Mang Werner | Privatperson | 16.05.2025 |
| Marktgasse 13 | Manser Eliane | Privatperson | 09.10.2023 |
| Marktgasse 16 | Kanton Appenzell Innerrhoden (Staat AI) | Öffentliche Hand | 07.07.2017 |
| Engelgasse 7 (Alptel) | Bischofberger Stefan | Privatperson | 27.12.2021 |
| Engelgasse 14 | Senn Orlando | Privatperson | 08.11.2019 |
| Engelgasse 15 | Fuster Sarah | Privatperson | 17.12.2024 |
| Engelgasse 16 | Sutter-Rusch Anna Marie | Privatperson | 06.02.2025 |
| Engelgasse 18 | Sutter Markus | Privatperson | 08.01.2018 |
| Poststrasse 7b | Schulgemeinde Appenzell | Öffentliche Hand | 12.08.2022 |
| Poststrasse 12 (Appenzeller Käse) | Fonds für Appenzeller Käse (Stiftung, CHE-110.303.158) | Stiftung | 22.08.1995 |

Zu den Belegen: Bei der Kirchgemeinde (Parz. 64) und beim Fonds für Appenzeller Käse (Parz. 18) gab es keinen Verkauf der ganzen Parzelle. Beide erscheinen aber 2021 bzw. 2019 als Veräusserer einer Teilfläche, mit Erwerbsdatum. Das belegt das Eigentum zu diesem Zeitpunkt. Bei den Firmen stammen UID und Sitz aus Zefix (REST, ohne Login). Bei Privatpersonen steht nur der Name, ohne Adresse.

**Korrektur einer Vermutung:** Bei Marktgasse 6 hatte der Lauf vom 08.11. «vermutlich öffentliche Hand (Rathaus)» notiert. Laut Handänderung gehört die Parzelle 78 (586 m², Gebäude Nr. 172) seit 2020 der Koller Huus AG. Den Rathaus-POI in OSM halte ich für falsch platziert. Die alte Notiz steht noch, die Korrektur ist angehängt.

**Nur als Notiz, `owner` bleibt leer:**
- Poststrasse 4: ½ Miteigentum seit 2024 bei Fässler Sascha, die andere Hälfte ist nicht publiziert.
- Hauptgasse 39: 2021 ging ein 1/3-Anteil an drei Geschwister Langenegger, die übrigen Anteile sind nicht publiziert.
- Hauptgasse 17 (Krone): Stockwerkeigentum, die Einheiten S5394 bis S5398 erscheinen in den Handänderungen.
- Weiter offen sind die Vermutungen vom 08.11.: Marktgasse 2 und Hauptgasse 6 (Parz. 67) Kanton AI, Hauptgasse 34 Kirchgemeinde, Hauptgasse 41 Raiffeisen.

**Offen:** 89 von 127 Adressen (77 Parzellen). Mit Eigentümer sind es jetzt 38.

## Anfrageliste

Weil ~/Downloads im Nachtlauf gesperrt ist, liegen die Dateien im Repo:
- `tools/anfragen/AI_Appenzell_offen_2026-12-14.csv`: 89 Adressen, Priorität 1: 24, 2: 37, 3: 28. Spalten: Link (geoportal.ch/ktai), Bemerkung, Eigentuemer (leer).
- `tools/anfragen/AI_Appenzell_Anleitung.txt`: Weg A ist die Einzelabfrage auf geoportal.ch (ungeprüft, ob dort Eigentümer ohne Login erscheinen). Weg B ist eine fertige Mail an das Grundbuch- und Erbschaftsamt AI (grundbuchamt@vd.ai.ch, verifiziert 08.11.2026). Nichts versendet.

Bitte beide Dateien bei Bedarf nach ~/Downloads/Retail Map Anfragen/ kopieren. Sie ersetzen AI_Appenzell.csv vom 08.11.

## Probleme

- `antworten_einlesen.py` ist beim Start abgebrochen (PermissionError auf ~/Downloads/Retail Map Anfragen/Parzellen/ZH_Zürich_Kreis_1.csv, siehe tools/logs/2026-12-14.log). Der Ordner Antworten war nicht lesbar (`ls` hängt). Antworten und Dateien `_nicht_zugeordnet_*.csv` konnte ich darum nicht prüfen.
- Die Handänderungs-PDFs decken nur Verkäufe und Erbgänge seit Mitte 2016 ab. Was länger nicht gehandelt wurde, bleibt offen.
- Kein Grundbuch- oder Eigentümerportal wurde abgefragt.
