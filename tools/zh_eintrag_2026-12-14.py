"""Eigentümerauskunft Zürich (Stadelhofen), Abfrage Kaito 14.12.2026: 10 Parzellen in den SEED.
Privatpersonen nur mit Namen, Wohnadressen nur im lokalen Register."""
import sys, csv
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import seed
Q = "Quelle: Grundbuch Zürich (objektwesen.zh.ch), Abfrage Kaito 14.12.2026"
P = "zürich (kreis 1)|"
R = [
 (["stadelhoferstrasse|41", "theaterstrasse|18"], "Oscar Weber AG", "Immobilien-AG/Firma", "AA3381", "CH739977918167",
  "Alleineigentum. Sitz Zürich, General-Guisan-Quai 40, 8002 Zürich."),
 (["stadelhoferstrasse|42"], "Agruna AG", "Immobilien-AG/Firma", "AA3173", "CH707791929978",
  "Alleineigentum. Sitz Zürich, Rämistrasse 31, 8001 Zürich."),
 (["stadelhoferplatz|1", "stadelhoferplatz|3"], "Stadt Zürich", "Öffentliche Hand", "AA4145", "CH599977809160",
  "Alleineigentum. Stadthausquai 17, 8001 Zürich."),
 (["theaterstrasse|1"], "Neue Zürcher Zeitung AG", "Immobilien-AG/Firma", "AA3207", "CH358099779197",
  "Alleineigentum. Sitz Zürich, Falkenstrasse 11, 8008 Zürich."),
 (["theaterstrasse|2", "goethestrasse|16"], "Genossenschaft Migros Zürich", "Genossenschaft", "AA3378", "CH688099917715",
  "Alleineigentum. Sitz Zürich, Pfingstweidstrasse 101, 8005 Zürich."),
 (["theaterstrasse|6", "goethestrasse|12"], "Schniter Annette Bettina und Schniter Barbara Christina (einfache Gesellschaft)", "Privat", "AA2772", "CH558099779129",
  "Gesamteigentum, einfache Gesellschaft Schniter. Privatpersonen, Adressen nur lokal im Register."),
 (["theaterstrasse|8"], "Böniger Guy Pascal und Böniger Joelle Christine (je 1/2)", "Privat", "AA3274", "CH467799918032",
  "Miteigentum je 1/2. Privatpersonen, Adressen nur lokal im Register."),
 (["theaterstrasse|9"], "Stadt Zürich", "Öffentliche Hand", "AA4144", "CH519180997778",
  "Alleineigentum. Stadthausquai 17, 8001 Zürich."),
 (["theaterstrasse|14"], "Seewarte AG", "Immobilien-AG/Firma", "AA2935", "CH427780999107",
  "Alleineigentum. Sitz Zürich, Kreuzstrasse 82, 8032 Zürich."),
 (["theaterstrasse|16"], "STWE: Galli Mario Francesco (3 Einheiten, 529/1000), Erbengemeinschaft Schwarzenbach Bruno, Raif Immo AG, Ileri Atilay", "Stockwerkeigentum", "AA2934", "CH407791809922",
  "Stockwerkeigentum, 6 Einheiten (1000/1000): AA2716GB 247/1000, AA2717GB 157/1000 und AA2721GB 125/1000 Galli Mario Francesco (privat); "
  "AA2718GB 158/1000 Erbengemeinschaft Schwarzenbach Bruno (privat); AA2719GB 157/1000 Raif Immo AG, Sitz Freienbach, Talstrasse 35, 8808 Pfäffikon SZ; "
  "AA2720GB 156/1000 Ileri Atilay (privat). Adressen der Privatpersonen nur lokal im Register."),
]
d = seed.load(); n = 0
for keys, o, t, en, eg, z in R:
    for k in keys:
        n += seed.merge(d, P + k, {"owner": o, "ownerType": t, "parcel": "Zürich " + en,
            "notes": f"{z} EGRID {eg}, Grundbuchamt Zürich (Altstadt). {Q}"}, "2026-12-14T22:15")
seed.save(d); print("neu/ergänzt:", n)

reg = Path.home() / "Downloads/Retail Map Anfragen/Register_privat_lokal.csv"
with open(reg, "a", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow([P + "theaterstrasse|6", "Schniter Annette Bettina; Schniter Barbara Christina (einfache Gesellschaft, Gesamteigentum)",
        "Schniter Annette Bettina: Johannes-Hirt-Strasse 33a, 8804 Au ZH · Schniter Barbara Christina: Pestalozzistrasse 41, 8032 Zürich",
        "Zürich AA2772", "Eigentümerauskunft Kanton Zürich", "14.12.2026"])
    w.writerow([P + "theaterstrasse|8", "Böniger Guy Pascal (1/2); Böniger Joelle Christine (1/2)",
        "Böniger Guy Pascal: Zweiackerstrasse 2, 8053 Zürich · Böniger Joelle Christine: Javastrasse 11, 8604 Volketswil",
        "Zürich AA3274", "Eigentümerauskunft Kanton Zürich", "14.12.2026"])
    w.writerow([P + "theaterstrasse|16", "STWE: Galli Mario Francesco (AA2716/2717/2721GB); Erbengemeinschaft Schwarzenbach Bruno (AA2718GB): Schwarzenbach Caroline Beatrice, Schwarzenbach Alexandra Anita; Ileri Atilay (AA2720GB)",
        "Galli: Böschacherstrasse 31, 8624 Grüt (Gossau ZH) · Schwarzenbach Caroline Beatrice: Speerstrasse 86, 8805 Richterswil · Schwarzenbach Alexandra Anita: Seestrasse 103, 8820 Wädenswil · Ileri: Glärnischstrasse 120, 8805 Richterswil",
        "Zürich AA2934", "Eigentümerauskunft Kanton Zürich", "14.12.2026"])
print("Register ergänzt")
