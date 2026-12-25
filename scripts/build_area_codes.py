"""Rebuild src/rapikan/data/area_codes.csv from the Indonesian Wikipedia list of area codes.

Source: https://id.wikipedia.org/wiki/Nomor_telepon_di_Indonesia (CC BY-SA 4.0).

Usage:
    curl -sL "https://id.wikipedia.org/w/index.php?title=Nomor_telepon_di_Indonesia&action=raw" -o raw.txt
    python scripts/build_area_codes.py raw.txt

The short `area` label of a code already in the CSV is kept, so labels people rely on don't change.
New codes get a label from the page: the bold (main) place if there is one, else the first city, else
the first regency.
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent.parent / "src" / "rapikan" / "data" / "area_codes.csv"

_LINE = re.compile(r"^\*\s*(0\d{2,3})\s*[-–]\s*(.+)$")
_HEADER = re.compile(r"^(={3,4})\s*(.+?)\s*\1$")
_LINK = re.compile(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]")
_BOLD = re.compile(r"'''(.+?)'''")
_SPLIT = re.compile(r"\s*[—―]\s*|,\s*(?:dan\s+)?|\s+dan\s+")


def _plain(text: str) -> str:
    return _LINK.sub(r"\1", text).replace("'''", "").strip()


def _unwrap_wilayah(text: str) -> str:
    """'Wilayah utara metropolitan X (A, B)—C' -> 'A, B—C'. Keeps nested parentheses inside."""
    while (m := re.search(r"Wilayah [^()]*?\(", text)):
        depth, i = 1, m.end()
        while i < len(text) and depth:
            depth += {"(": 1, ")": -1}.get(text[i], 0)
            i += 1
        text = text[:m.start()] + text[m.end():i - 1] + text[i:]
    return text


def _regions(desc: str) -> list[str]:
    text = _unwrap_wilayah(_plain(desc))
    # 'Seluruh Kabupaten dan Kota ...' is one region, not two.
    text = re.sub(r"Seluruh Kabupaten dan Kota", "Seluruh_Kabupaten_dan_Kota", text)
    parts, depth, cur = [], 0, ""
    # Split only outside parentheses, so 'Kabupaten Bogor (kecuali Kewedanaan Jonggol)' stays whole.
    for tok in re.split(r"(\(|\))", text):
        if tok == "(":
            depth += 1
        elif tok == ")":
            depth -= 1
        if depth == 0 and tok not in "()":
            pieces = _SPLIT.split(tok)
            cur += pieces[0]
            for p in pieces[1:]:
                parts.append(cur)
                cur = p
        else:
            cur += tok
    parts.append(cur)
    return [re.sub(r"\s+", " ", p.replace("_", " ")).strip() for p in parts if p.strip()]


def _label(desc: str, regions: list[str]) -> str:
    bold = _BOLD.search(desc)
    pick = _plain(bold.group(1)) if bold else next((r for r in regions if r.startswith("Kota ")), regions[0])
    pick = re.sub(r"^(Kabupaten|Kota|Daerah Wisata)\s+", "", pick)
    return re.split(r"\s+(?:bagian|daratan|kepulauan|kawasan|wilayah)\b|\s*\(", pick)[0].strip()


def parse(raw: str) -> dict[str, dict]:
    codes: dict[str, dict] = {}
    province = ""
    for line in raw.splitlines():
        line = line.strip()
        if (h := _HEADER.match(line)) and not h.group(2).startswith("Area"):
            province = h.group(2)
            continue
        if not (m := _LINE.match(line)):
            continue
        code, desc = m.groups()
        regions = _regions(desc)
        entry = codes.setdefault(code, {"area": _label(desc, regions), "province": [], "regions": []})
        if province not in entry["province"]:
            entry["province"].append(province)
        entry["regions"] += [r for r in regions if r not in entry["regions"]]
    return codes


def main(raw_path: str) -> None:
    codes = parse(Path(raw_path).read_text(encoding="utf-8"))
    old = {}
    if CSV_PATH.exists():
        with CSV_PATH.open(encoding="utf-8", newline="") as f:
            old = {row["code"]: row["area"] for row in csv.DictReader(f)}
    with CSV_PATH.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["code", "area", "province", "regions"])
        for code in sorted(codes):
            e = codes[code]
            w.writerow([code, old.get(code, e["area"]), "; ".join(e["province"]), "; ".join(e["regions"])])
    print(f"wrote {len(codes)} codes to {CSV_PATH}")


if __name__ == "__main__":
    main(sys.argv[1])
