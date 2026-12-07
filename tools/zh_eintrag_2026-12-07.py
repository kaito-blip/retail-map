"""Eigentümerauskunft Zürich (Enge), Abfrage Kaito 07.12.2026: 5 Parzellen in den SEED (keine Privatpersonen)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import seed
Q = "Quelle: Grundbuch Zürich (objektwesen.zh.ch), Abfrage Kaito 07.12.2026"
P = "zürich (übrige kreise)|"
R = [
 (["bederstrasse|2"], "Stadt Zürich", "Öffentliche Hand", "EN2631", "CH549199779602", "Alleineigentum. Stadthausquai 17, 8001 Zürich."),
 (["bederstrasse|65", "bederstrasse|67", "bederstrasse|77", "bederstrasse|77a", "bederstrasse|81", "bederstrasse|85"],
  "Swisscanto Anlagestiftung", "Fonds/Anlagestiftung", "EN1534", "CH619194997715", "Alleineigentum. Sitz Zürich, Bahnhofstrasse 9, 8001 Zürich."),
 (["seestrasse|3"], "Stadt Zürich", "Öffentliche Hand", "EN1287", "CH427796999157", "Alleineigentum. Stadthausquai 17, 8001 Zürich."),
 (["seestrasse|2"], "Stadt Zürich", "Öffentliche Hand", "EN3023", "CH257599719190", "Alleineigentum. Stadthausquai 17, 8001 Zürich."),
 (["seestrasse|47"], "Swiss Life Asset Management AG", "Immobilien-AG/Firma", "EN1855", "CH559599779112", "Alleineigentum. Sitz Zürich, General-Guisan-Quai 40, 8002 Zürich."),
]
d = seed.load(); n = 0
for keys, o, t, en, eg, z in R:
    for k in keys:
        n += seed.merge(d, P + k, {"owner": o, "ownerType": t, "parcel": "Zürich " + en,
            "notes": f"{z} EGRID {eg}, Grundbuchamt Enge-Zürich. {Q}"}, "2026-12-07T22:55")
seed.save(d); print("neu/ergänzt:", n)
