"""Eigentumsauskunft Basel (MapBS), Abfrage Kaito 08.12.2026, Block 1 (8 Parzellen) + Übertrag Gerbergasse 15-29 von gleicher Parzelle.
Privatpersonen nur Name; Wohnadressen ins lokale Register."""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import seed
Q = "Eigentumsauskunft MapBS, Abfrage Kaito 08.12.2026"
P = "basel|"
R = [
 (["marktgasse|6"], "Schneiter Eva Henriette Maria", "Privatperson", "CH456389776754", "Alleineigentum, Parzelle 217 m²."),
 (["marktgasse|12"], "Nussberger Hans Willi", "Privatperson", "CH667089674361", "Alleineigentum, Parzelle 81 m², auch Stadthausgasse 22."),
 (["marktgasse|16"], "Univest AG", "Immobilien-AG/Firma", "CH698971586752", "Alleineigentum, Sitz St. Alban-Vorstadt 72, 4052 Basel. Parzelle 175 m², auch Stadthausgasse 18."),
 (["falknerstrasse|1"], "Stockwerkeigentum: Dederding Heidi Rosmarie; Kessenich Christian; Marionnaud Switzerland AG", "Stockwerkeigentum", "CH146789709525",
  "Stockwerkeigentum, Parzelle 231 m², auch Rüdengasse 3. Marionnaud Switzerland AG, Industriestrasse 38, 8117 Fällanden."),
 (["falknerstrasse|5"], "Anlagestiftung Swiss Life", "Fonds/Anlagestiftung", "CH998970776796", "Alleineigentum, Sitz General Guisan-Quai 40, 8002 Zürich. Parzelle 109 m²."),
 (["falknerstrasse|8"], "Zedrima AG", "Immobilien-AG/Firma", "CH107967358943", "Alleineigentum, Sitz Riehenstrasse 74, 4058 Basel. Parzelle 140 m²."),
 (["falknerstrasse|11"], "Asga Pensionskasse Genossenschaft", "Pensionskasse", "CH938970677720", "Alleineigentum, Sitz Rosenbergstrasse 16, 9001 St. Gallen. Parzelle 603 m², auch Pfluggässlein 8."),
 (["falknerstrasse|13"], "Helvetische Immobilien AG", "Immobilien-AG/Firma", "CH176770778935", "Stockwerkeigentum, angezeigt: Helvetische Immobilien AG, Alpenstrasse 15, 6300 Zug. Parzelle 99 m², auch Pfluggässlein 14."),
]
PRIVAT = [
 ("basel|marktgasse|6", "Schneiter Eva Henriette Maria", "Paganweg 8, 2560 Nidau", "Basel 1557 (Sektion 1)"),
 ("basel|falknerstrasse|1", "Dederding Heidi Rosmarie, Kessenich Christian", "Dederding Heidi Rosmarie: Falknerstrasse 1, 4001 Basel; Kessenich Christian: Hinterbergstrasse 26, 6312 Steinhausen", "Basel 0213 (Sektion 6)"),
]
d = seed.load(); n = 0
for keys, o, t, eg, z in R:
    for k in keys:
        n += seed.merge(d, P + k, {"owner": o, "ownerType": t, "notes": f"{z} EGRID {eg}. {Q}"}, "2026-12-08T12:15")
# Übertrag gleiche Parzelle (Gerbergasse 15/17/19 = 6/208, 25/29 = 6/240)
import re, collections
by = collections.defaultdict(list)
for k, r in d.items():
    if k.startswith(P):
        m = re.search(r"Basel (\d+) \(Sektion (\d+)", r.get("parcel") or "")
        if m: by[m.groups()].append(k)
for keys in by.values():
    src = next((d[k] for k in keys if (d[k].get("owner") or "").strip()), None)
    if not src: continue
    for k in keys:
        if not (d[k].get("owner") or "").strip():
            n += seed.merge(d, k, {"owner": src["owner"], "ownerType": src.get("ownerType", ""), "notes": "Eigentümer von gleicher Parzelle übernommen (08.12.2026)."}, "2026-12-08T12:15")
seed.save(d); print("neu/ergänzt:", n)
REG = Path.home() / "Downloads/Retail Map Anfragen/Register_privat_lokal.csv"
with open(REG, "a", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter=";")
    for k, name, adr, parz in PRIVAT: w.writerow([k, name, adr, parz, "Eigentumsauskunft MapBS", "08.12.2026"])
