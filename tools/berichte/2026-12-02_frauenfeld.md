# Frauenfeld (TG), Folgelauf 02.12.2026

Die Stadt wurde schon am 08.11.2026 bearbeitet. Deshalb lief heute nur Schritt 4 (Eigentümer) für die offenen Adressen.

## Strassen
Keine Änderung: Zürcherstrasse (Kern Nr. 130 bis 245), Bahnhofstrasse, Bahnhofplatz, Rheinstrasse, Freie-Strasse, Promenadenstrasse, Rathausplatz, Bankplatz.

## Zahlen
- Adressen im SEED: 227, alle mit Parzelle und E-GRID
- Neue Mieter: 0 (kein Adresslauf)
- Register-Abgleich (`register_abgleich.py --schreiben`, mit HOME=/tmp/rmhome): **0 neu**, 20 bestätigt
- **Neue Eigentümer: 7** (vorher 20, jetzt 27)
  - **Einkaufszentrum Passage, Bahnhofplatz 68, 70, 72, 70-72 und Bahnhofstrasse 70** (Parzellen 41 und 1813): Räschle Stiftung (CHE-478.328.612, Frauenfeld) und Helvetia Schweizerische Lebensversicherungsgesellschaft AG (CHE-100.912.410, Basel). Quelle: immobilienbusiness.ch vom 01.07.2024 und 28.08.2025, die beide Eigentümer der «Passage, Bahnhofplatz 68-72» nennen. Verwaltung: EBV Immobilien AG (CHE-100.918.134, Urdorf). Nicht bekannt ist, ob die beiden Miteigentümer sind oder je eine Parzelle besitzen; das steht in notes. ownerType ist «Versicherung». Die frühere Vermutung «Migros» ist überholt: Migros Ostschweiz war von 1993 bis 2023 nur Generalmieterin.
  - **Rathausplatz 2, Schloss Frauenfeld**: Kanton Thurgau, Öffentliche Hand, seit 1958. Quelle: Jurybericht zum Projektwettbewerb Schloss Frauenfeld, Kantonales Hochbauamt TG 2022.
  - **Zürcherstrasse 180, Haus Reding**: Stadt Frauenfeld, Öffentliche Hand. Quelle: Protokoll des Gemeinderats vom 20.05.2019, Traktandum 230 («Liegenschaften Finanzvermögen»). Einen späteren Verkauf habe ich nicht gefunden.
- Nur als Hinweis in notes, owner bleibt leer:
  - Zürcherstrasse 188 (Regierungsgebäude): vermutlich Kanton Thurgau
  - Zürcherstrasse 194a und 196a: vermutlich PK Thurgau, gleiches E-GRID wie Nr. 192 bis 196
  - Parzelle 368 (Promenadenstrasse 12, 12a, 14): Das Staatsarchiv verzeichnet ein Dossier über den Verkauf einer «Parzelle 368» an die Gebäudeversicherung (1998). Ob das dieselbe Parzelle ist, ist ungeprüft.
  - Bahnhofstrasse 70-72 (Micasa, Parzelle 1840): Die Migros-Vermutung ist relativiert.
- UID und Sitz aus Zefix (REST, ohne Login) bei allen neuen Firmen und Stiftungen ergänzt.
- **Offen: 200** Adressen ohne Eigentümer, auf 162 Parzellen

## Anfragelisten
- `tools/anfragen/TG_Frauenfeld.csv` (nicht committet): 162 Zeilen nach E-GRID, Prio 1/2/3 = 35/58/69. Spalte Eigentuemer ist leer. Spalte Link ist ein ThurGIS-Kartenausschnitt mit E/N aus der OSM-Koordinate; der Aufbau ist abgeleitet und nicht geöffnet.
- `tools/anfragen/TG_Frauenfeld_Anleitung.txt`: ThurGIS-Einzelauskunft durch Kaito mit Limits, dazu ein Mailentwurf an das Grundbuchamt und Notariat Frauenfeld (gnf@tg.ch, verifiziert 08.11.2026) für Prio 2 und 3. Nicht versendet.
- **Bitte beide Dateien nach `~/Downloads/Retail Map Anfragen/` kopieren** (siehe Probleme).

## Probleme
- `~/Downloads` war in diesem Lauf nicht erreichbar, jedes `ls` hing. Folgen:
  - Die Anfrageliste liegt nur in tools/anfragen.
  - `Antworten/` und die Dateien `_nicht_zugeordnet_*.csv` konnten nicht gelesen werden. Ob es Antworten für TG gibt, ist unbekannt.
  - Die alte Liste in Downloads (Stand 08.11., 168 Zeilen) wurde nicht ersetzt.
- Kein Grundbuch- oder Eigentümerportal wurde abgefragt, kein Formular abgesendet, keine Mail versendet.
- Zum Manor-Gebäude (Zürcherstrasse 138) gibt es keine öffentliche Quelle. Es ist Prio 1 in der Liste.
