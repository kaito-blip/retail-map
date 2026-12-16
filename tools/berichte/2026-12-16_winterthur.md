# Winterthur (ZH), Folgelauf 16.12.2026

Die Stadt wurde schon am 08.11.2026 bearbeitet. Heute lief deshalb nur Schritt 4 (Eigentümer) für die 230 offenen Adressen.

**Strassen** (unverändert): Marktgasse, Untertor, Obertor, Steinberggasse, Stadthausstrasse.
**Adressen:** 258. **Neue Mieter:** 0 (heute nicht gesucht). **Neue Eigentümer:** 42 (vorher 28, jetzt 70). **Offen:** 188 Adressen auf 162 Parzellen.

## Neue Eigentümer

| Adressen | Eigentümer | Beleg |
|---|---|---|
| Steinberggasse 3, 4, 5, 6, 7, 8, 9, 10, 19, 21, 39, 41, 52, 57, 65; Obertor 23, 23a, 27, 29; Stadthausstrasse 91 | Stiftung für Kunst, Kultur und Geschichte (SKKG) / Terresta AG | Portfolio auf terresta.ch, Abruf 16.12.2026 |
| Obertor 3 | SKKG / Terresta AG | Terresta-Magazin 27.11.2025 |
| Obertor 16, 22, 26, 32; Stadthausstrasse 19, 21, 31 (ST10053) | Stadt Winterthur | Stadtratsbeschlüsse 20.03.2019 und 07.07.2021 («städtische Parzelle») |
| Steinberggasse 13 (ST7283) | Stadt Winterthur | Stadtratsbeschluss SR.20.336-1, 27.05.2020 |
| Marktgasse 25 (Waaghaus) | Stadt Winterthur | Stadtratsbeschluss 02.04.2025 |
| Marktgasse 20, Stadthausstrasse 57 (Rathaus) | Stadt Winterthur | Stadtratsbeschluss 2026/255, 04.03.2026 |
| Stadthausstrasse 4a, 4 (Stadthaus) | Stadt Winterthur | Antwort Stadtrat GGR-Nr. 2013/100, 16.04.2014 |
| Untertor 24 | Profond Anlagestiftung, seit 04.12.2025 | SPS Finanzbericht 2025, immobilienbusiness.ch 28.01.2026 |
| Untertor 30 | Zürcher Kantonalbank | Stadtratsbeschluss SR.21.490-1, 30.06.2021 |
| Stadthausstrasse 81 | Società Cooperativa Winterthur | Stadtratsbeschluss SR.19.926-1, 18.12.2019 |
| Stadthausstrasse 119 (Casinotheater) | Casino Immobilien AG Winterthur | Jahresrechnung 2022 |
| Marktgasse 37a / Stadthausstrasse 105 / 115 / 8a | assetimmo / UBS Investment Foundation 1 / PSP Properties AG / Stadt Winterthur | gleiche Parzelle wie Marktgasse 31 / 70 / 74 und Stadthausstrasse 8 |

**Abgeleitet oder älter, bei Gelegenheit gegenprüfen:**
- Untertor 24: Keine Quelle nennt Profond und die Hausnummer zusammen. SPS führte am Untertor nur Nr. 24 und hat sie per 04.12.2025 verkauft; die Presse nennt Profond als Käuferin eines SPS-Hauses am Untertor.
- SKKG: Ob im Grundbuch die Stiftung oder die Terresta AG steht, ist nicht geprüft. Laut skkg.ch gehören die meisten Häuser der Terresta AG.
- Rathaus und Waaghaus: Die Beschlüsse belasten Sanierungen dem Verwaltungsvermögen, nennen das Eigentum aber nicht wörtlich.
- Stadthausstrasse 81 (Stand 2019), Stadthaus (2014), Casinotheater (2022): seither nicht bestätigt.

**Nur als Notiz, `owner` bleibt leer:**
- Marktgasse 22 und Stadthausstrasse 59: vermutlich Club zur Geduld (Kauf 1995 laut Winterthur Glossar).
- Marktgasse 53 (Altes Stadthaus): vermutlich Stadt Winterthur.
- Marktgasse 58: SKKG hat ihren Miteigentumsanteil 2025 verkauft, Käuferschaft nicht genannt.
- Steinberggasse 1: vermutlich SKKG / Terresta AG (gleiche Parzelle wie Nr. 3).
- Steinberggasse 51: Privatpersonen, in einem Stadtratsbeschluss vom Januar 2026 genannt. Wie in Register-Runde 4 nicht eingetragen.

## Register

Neue Dateien: `skkg_terresta.csv` (217 Adressen, auch ausserhalb Winterthurs), `stadt_winterthur_3.csv`, `winterthur_dokumente.csv`. In anderen Städten der Retail Map ergab das keine neuen Treffer. Vergleich mit dem Stand vor dem Lauf: kein bestehender Wert überschrieben.
UID und Sitz aus Zefix ergänzt für SKKG, Profond, ZKB und Casino Immobilien AG. Für die Società Cooperativa gab es in Zefix keinen Treffer.

## Anfrageliste

- `~/Downloads/Retail Map Anfragen/ZH_Winterthur.csv`, gleicher Inhalt in `tools/anfragen/ZH_Winterthur_offen_2026-12-16.csv`: 162 Parzellen, Priorität 1: 66, 2: 67, 3: 29. Ersetzt die Liste vom 08.11.2026, in der nichts eingetragen war.
- Neu mit Spalte Link (Muster portal.objektwesen.zh.ch wie in Zürich, bfsNr 230). Für Winterthur nicht getestet, weil keine Abfrage abgesendet wurde.
- `ZH_Winterthur_Anleitung.txt`: Einzelabfrage (5 pro Tag) und Mail-Entwurf an das Notariat Winterthur-Altstadt. Nichts versendet. Adresse am 08.11.2026 verifiziert, heute nicht erneut geprüft.

## Probleme

- `antworten_einlesen.py` ist beim Start abgebrochen (PermissionError auf ~/Downloads, siehe Log). In dieser Sitzung war der Ordner lesbar: Antworten ist leer, es gibt keine `_nicht_zugeordnet_*.csv`.
- stadt.winterthur.ch verlangt 10 Sekunden Abstand zwischen Abrufen. Darum wurden nur einzelne Beschlüsse geöffnet, nicht das ganze Archiv. Weitere Unterschutzstellungen mit Eigentümernamen sind möglich.
- Für die meisten Häuser an Marktgasse und Untertor fand sich kein öffentlicher Beleg. Dort führt der Weg über das Notariat.
- Kein Grundbuch- oder Eigentümerportal wurde abgefragt.
