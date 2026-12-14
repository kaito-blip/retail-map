"""Eigentumsauskunft Basel (MapBS), Abfrage Kaito 14.12.2026: 10 Parzellen Falknerstrasse/Dufourstrasse.
Privatpersonen nur Name; Wohnadressen ins lokale Register."""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import seed
Q = "Eigentumsauskunft MapBS, Abfrage Kaito 14.12.2026"
P = "basel|"
R = [
 ("falknerstrasse|7", "Walter Bros. AG", "Immobilien-AG/Firma", "6", "219", "CH907067778982", "Alleineigentum, Sitz Ringstrasse 9, 4123 Allschwil. Parzelle 193 m²."),
 ("falknerstrasse|17", "Swiss Life Asset Managers Luxembourg", "Fonds/Anlagestiftung", "4", "4", "CH489789677084", "Alleineigentum, 4a rue Albert Borschette, L-1246 Luxembourg. Parzelle 182 m², auch Pfluggässlein 5."),
 ("falknerstrasse|19", "Helvetia Schweizerische Lebensversicherungsgesellschaft AG", "Versicherung", "4", "36", "CH567289678794", "Alleineigentum, St. Alban-Anlage 26, 4052 Basel. Parzelle 641 m², auch Weisse Gasse 6."),
 ("falknerstrasse|29", "Stawega Immobilien AG", "Immobilien-AG/Firma", "4", "34", "CH867989676321", "Alleineigentum, Sitz Weisse Gasse 14, 4001 Basel. Parzelle 152 m², auch Weisse Gasse 14."),
 ("falknerstrasse|33", "Weiss David Andreas, Weiss Lukas Balthasar, Weiss Wagner Dieter Oliver", "Privat", "4", "30", "CH558789726766", "Drei Privatpersonen (Art des Eigentums in der Auskunft nicht angegeben), Adressen nur lokal im Register. Parzelle 309 m², auch Weisse Gasse 22."),
 ("falknerstrasse|37", "Swiss Prime Site Immobilien AG", "Immobilien-AG/Firma", "4", "26", "CH838979676384", "Alleineigentum, Hardstrasse 201, 8005 Zürich. Parzelle 751 m², auch Barfüsserplatz 3 und Weisse Gasse 26."),
 ("dufourstrasse|25", "Anlagestiftung Pensimo für Personalvorsorge-Einrichtungen", "Fonds/Anlagestiftung", "5", "1650", "CH138971675712", "Alleineigentum, Obstgartenstrasse 19, 8006 Zürich. Parzelle 431 m²."),
 ("dufourstrasse|36", "Picassoplatz AG", "Immobilien-AG/Firma", "4", "2516", "CH276779288967", "Alleineigentum, Aeschenvorstadt 1, 4051 Basel. Parzelle 996 m², auch Brunngässlein 12."),
 ("dufourstrasse|38", "Basler Kantonalbank", "Bank", "4", "1145", "CH507067878991", "Alleineigentum, Aeschenvorstadt 41, 4051 Basel. Parzelle 736 m²."),
 ("dufourstrasse|40", "COBAB AG", "Immobilien-AG/Firma", "4", "290", "CH776779888908", "Alleineigentum, Wiesenstrasse 9, 8008 Zürich. Parzelle 1676 m², auch Dufourstrasse 40a."),
]
d = seed.load(); n = 0
for k, o, t, sek, parz, eg, z in R:
    n += seed.merge(d, P + k, {"owner": o, "ownerType": t, "parcel": f"Basel {parz} (Sektion {sek})",
        "notes": f"{z} EGRID {eg}. {Q}"}, "2026-12-14T22:20")
seed.save(d); print("neu/ergänzt:", n)
reg = Path.home() / "Downloads/Retail Map Anfragen/Register_privat_lokal.csv"
with open(reg, "a", encoding="utf-8", newline="") as f:
    csv.writer(f, delimiter=";").writerow([P + "falknerstrasse|33", "Weiss David Andreas; Weiss Lukas Balthasar; Weiss Wagner Dieter Oliver",
        "Weiss David Andreas: Lochgasse 11, 5722 Gränichen · Weiss Lukas Balthasar: Hörnlistrasse 6, 8330 Pfäffikon · Weiss Wagner Dieter Oliver: keine Adresse angegeben",
        "Basel 30 (Sektion 4)", "Eigentumsauskunft MapBS", "14.12.2026"])
print("Register ergänzt")
