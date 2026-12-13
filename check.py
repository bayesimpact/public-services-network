"""Offline metadata checks. Reviewers still verify rights and disclosure risk."""
import json
import re
from pathlib import Path
from datetime import date
from urllib.parse import urlparse

fields = set("country publisher source license license_evidence retrieved start end scope unit question numerator denominator method bias alternative ai".split())
files = sorted(Path("countries").rglob("*.json"))
if not files:
    raise SystemExit("Missing catalogue")
for p in files:
    r = json.loads(p.read_text(encoding="utf8"))
    if not re.fullmatch(r"countries/[A-Z]{2}/[a-z0-9-]+\.json", p.as_posix()) or set(r) != fields:
        raise SystemExit(f"{p}: check path and fields")
    if any(type(r[k]) is not str or not r[k].strip() for k in fields - {"numerator", "denominator"}):
        raise SystemExit(f"{p}: incomplete metadata")
    if p.parent.name != r["country"] or r["license"] not in {"Licence Ouverte 2.0","CC BY 4.0","CC0 1.0"}:
        raise SystemExit(f"{p}: country or licence needs review")
    for k in ["source","license_evidence"]:
        u = urlparse(r[k])
        if u.scheme != "https" or not u.hostname or u.username:
            raise SystemExit(f"{p}: public HTTPS URL required")
    a,b,c = [date.fromisoformat(r[k]) for k in ("start","end","retrieved")]
    x,n = r["numerator"],r["denominator"]
    if not (a <= b <= c and type(x) is int and type(n) is int and 0 <= x <= n and n > 0):
        raise SystemExit(f"{p}: invalid dates or counts")
    print(f"{p}: {x}/{n} ({x/n:.1%})")
