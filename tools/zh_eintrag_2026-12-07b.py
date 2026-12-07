"""Eigentümerauskunft Zürich (Stadelhofen), Abfrage Kaito 07.12.2026: 5 Parzellen in den SEED (keine Privatpersonen)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import seed
Q = "Quelle: Grundbuch Zürich (objektwesen.zh.ch), Abfrage Kaito 07.12.2026"
P = "zürich (kreis 1)|"
R = [
 (["stadelhoferstrasse|10"], "Genossenschaft ZFV-Unternehmungen", "Genossenschaft", "AA3369", "CH349199778086", "Alleineigentum. Sitz Zürich, Flüelastrasse 51, 8047 Zürich."),
 (["stadelhoferstrasse|18", "stadelhoferstrasse|20"], "Immobilien-Anlagestiftung Turidomus", "Fonds/Anlagestiftung", "AA3361", "CH779177819968", "Alleineigentum. Sitz Zürich, Obstgartenstrasse 19, 8006 Zürich."),
 (["stadelhoferstrasse|22"], "Immobilien-Anlagestiftung Turidomus", "Fonds/Anlagestiftung", "AA3360", "CH667799918061", "Alleineigentum. Sitz Zürich, Obstgartenstrasse 19, 8006 Zürich."),
 (["stadelhoferstrasse|28", "stadelhoferstrasse|30"], "FALEM Immobilien AG", "Immobilien-AG/Firma", "AA3359", "CH658099779192",
  "Stockwerkeigentum, alle 8 Einheiten AA3154GB bis AA3161GB (1000/1000) bei FALEM Immobilien AG, Sitz Zürich, Okenstrasse 6, 8037 Zürich."),
 (["stadelhoferstrasse|33"], "Helsana Zusatzversicherungen AG", "Versicherung", "AA3425", "CH707791819914", "Alleineigentum. Sitz Dübendorf, Zürichstrasse 130, 8600 Dübendorf."),
]
d = seed.load(); n = 0
for keys, o, t, en, eg, z in R:
    for k in keys:
        n += seed.merge(d, P + k, {"owner": o, "ownerType": t, "parcel": "Zürich " + en,
            "notes": f"{z} EGRID {eg}, Grundbuchamt Zürich (Altstadt). {Q}"}, "2026-12-07T23:00")
seed.save(d); print("neu/ergänzt:", n)
