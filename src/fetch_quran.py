"""
Fetch the complete Quran (Uthmani script, Hafs) from the quran.com v4 API
and cache it locally as JSON + a normalized letter-only version.

Run:  python3 src/fetch_quran.py
Writes:
  data/quran_uthmani.json   raw API payload (6236 verses)
  data/chapters.json        sura metadata
Verifies: 114 suras, 6236 verses, 1:1 ... 114:6.
"""

import json
import os
import re
import time
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
DATA = os.path.join(ROOT, "data")
os.makedirs(DATA, exist_ok=True)

API = "https://api.quran.com/api/v4/quran/verses/uthmani"

# ---------------------------------------------------------------- fetch
# (the API ignores per_page and returns the whole Quran in one payload;
#  the raw payload is cached so re-normalization needs no re-download)
raw_path = os.path.join(DATA, "quran_uthmani.json")
chap_path = os.path.join(DATA, "chapters.json")
if os.path.exists(raw_path) and os.path.exists(chap_path):
    with open(raw_path, encoding="utf-8") as fh:
        verses = json.load(fh)["verses"]
    with open(chap_path, encoding="utf-8") as fh:
        chapters = json.load(fh)
    print(f"  using cached {len(verses)} verses")
else:
    req = urllib.request.Request(API,
                                 headers={"User-Agent": "research-audit/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        payload = json.load(r)
    verses = payload["verses"]
    print(f"  fetched {len(verses)} verses in one payload")

    # chapter metadata
    req = urllib.request.Request(
        "https://api.quran.com/api/v4/chapters?language=en",
        headers={"User-Agent": "research-audit/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        chapters = json.load(r)["chapters"]

    with open(raw_path, "w", encoding="utf-8") as fh:
        json.dump({"verses": verses}, fh, ensure_ascii=False, indent=1)
    with open(chap_path, "w", encoding="utf-8") as fh:
        json.dump(chapters, fh, ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- verify
keys = [v["verse_key"] for v in verses]
surat = sorted({int(k.split(":")[0]) for k in keys})
print(f"verses: {len(verses)}   suras: {len(surat)}")
assert len(verses) == 6236, "expected 6236 verses (Hafs)"
assert surat == list(range(1, 115)), "expected suras 1..114"
assert keys[0] == "1:1" and keys[-1] == "114:6"

# ---------------------------------------------------------------- normalize
# Uthmani orthography notes (this matters — an earlier version of this
# normalization was WRONG and is documented as a fixed bug):
#  - the Uthmani text writes many medial/final alefs as a SUPERSCRIPT
#    alef (U+0670), e.g. ٱلْمَلَـٰٓئِكَةِ: U+0670 must be MAPPED TO ا,
#    not stripped, or letters are silently deleted;
#  - hamza carriers ٱ (U+0671), أ (U+0623), إ (U+0625) all normalize to
#    plain ا (U+0627) for matching; آ (U+0622) -> ا (one letter);
#  - harakat / madda / waqf signs / tatweel are stripped.
HARAKAT = re.compile(
    "[\u0610-\u061A\u064B-\u065F\u06D6-\u06ED\u08F0-\u08FF\u0640]")
ALEF_MAP = str.maketrans({
    "\u0622": "\u0627", "\u0623": "\u0627", "\u0625": "\u0627",
    "\u0671": "\u0627", "\u0670": "\u0627"})


def normalize(t):
    t = t.translate(ALEF_MAP)
    t = HARAKAT.sub("", t)
    t = " ".join(t.split())                  # collapse spaces
    return t

norm = [{"verse_key": v["verse_key"], "text": normalize(v["text_uthmani"])}
        for v in verses]
with open(os.path.join(DATA, "quran_normalized.json"), "w", encoding="utf-8") as fh:
    json.dump(norm, fh, ensure_ascii=False, indent=1)

words = []
letters = 0
for v in norm:
    ws = v["text"].split()
    words.extend(ws)
    letters += sum(len(w) for w in ws)

basmala = normalize("بِسْمِ ٱللَّهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ")
print(f"normalized: {len(words)} word tokens, {len(set(words))} distinct forms, "
      f"{letters} letters")
print(f"basmala normalized = '{basmala}' "
      f"({sum(c.isalpha() or '\u0621' <= c <= '\u064a' for c in basmala)} letters)")
print("OK - data verified and cached")
