# Schaffhausen, Folgelauf 01.12.2026

Die Stadt wurde schon am 08.11.2026 bearbeitet. Heute lief deshalb nur Schritt 4 (Eigentümer) für die offenen Adressen.

## Stand
- Strassen (unverändert): Vordergasse, Vorstadt, Fronwagplatz, Webergasse, Schwertstrasse, Oberstadt
- Adressen im SEED: 226
- Neue Mieter: 0 (kein Adresslauf)
- Neue Eigentümer: 0
- Mit Eigentümer: 5 (Schwertstrasse 6, Vorstadt 33: UBS Interswiss; Vordergasse 3: AXA Anlagestiftung; Vorstadt 67/69: UBS AST 4)
- Offen: 221 Adressen auf 177 Parzellen, alle mit Parzelle und E-GRID

## Was gelaufen ist
- `register_abgleich.py --schreiben` (mit leerem PARZ-Verzeichnis, weil ~/Downloads gesperrt ist): 36'649 Registerzeilen, 0 neue Eigentümer, 0 neue Hinweise, 16 Konflikte (keiner in Schaffhausen), index.html unverändert.
- Webrecherche zu Manor (Fronwagplatz 1), Coop City (Vordergasse 69), städtischen Liegenschaften und Fondskäufen: kein belastbarer Eigentümer. Ein Artikel von 2022 meldet einen Kauf von Immofonds suburban «in der Altstadt Schaffhausen», nennt im Text aber eine St. Galler Adresse. Er wurde deshalb nicht verwendet. Das Liegenschaftsverzeichnis von Immofonds suburban ist ein Kandidat für die nächste Register-Runde.

## Anfrageliste
- tools/anfragen/SH_Schaffhausen.csv: 177 Parzellen, nach Priorität (1 = Brands 29, 2 = übrige Läden 54, 3 = ohne Mieter 94), Spalte Eigentuemer leer
- tools/anfragen/SH_Schaffhausen_Anleitung.txt: Mailentwurf an das Kantonale Grundbuchamt (nicht versendet)
- Beide Dateien sind nicht committet. ~/Downloads war gesperrt, deshalb liegen sie nicht in «Retail Map Anfragen».

## Amtsadresse
gbamt@sh.ch ist nur teilverifiziert. Ein Formular-PDF auf sh.ch (abgerufen 01.12.2026) nennt noch gbamt@ktsh.ch. Die Amtsseite auf sh.ch lädt ihren Inhalt per JavaScript und war nicht lesbar.

## Probleme
- ~/Downloads im Nachtlauf gesperrt (PermissionError, `ls` hängt). `antworten_einlesen.py` brach beim Start ab (Log 2026-12-01). Antworten und `_nicht_zugeordnet_*.csv` konnten deshalb weder eingelesen noch geprüft werden.
