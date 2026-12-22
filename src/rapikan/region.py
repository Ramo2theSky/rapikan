"""City names: 'Jaksel', 'Jakarta Sel.', 'DKI Jakarta Selatan' -> 'Jakarta Selatan'."""
from __future__ import annotations

import re
from difflib import get_close_matches

from ._utils import is_blank

CITIES = ["Jakarta Selatan", "Jakarta Pusat", "Jakarta Barat", "Jakarta Timur", "Jakarta Utara",
          "Surabaya", "Bandung", "Semarang", "Medan", "Yogyakarta", "Denpasar", "Makassar", "Bogor",
          "Depok", "Tangerang", "Tangerang Selatan", "Bekasi", "Malang", "Palembang", "Balikpapan"]
ALIASES = {"jaksel": "Jakarta Selatan", "jakpus": "Jakarta Pusat", "jakbar": "Jakarta Barat",
           "jaktim": "Jakarta Timur", "jakut": "Jakarta Utara", "tangsel": "Tangerang Selatan",
           "sby": "Surabaya", "bdg": "Bandung", "smg": "Semarang", "mdn": "Medan", "jogja": "Yogyakarta",
           "yogya": "Yogyakarta", "jogjakarta": "Yogyakarta", "dps": "Denpasar", "mks": "Makassar",
           "plg": "Palembang", "bpn": "Balikpapan"}
_EXPAND = {"sel": "selatan", "pst": "pusat", "brt": "barat", "tim": "timur", "utr": "utara"}
_DROP = {"kota", "kab", "kabupaten", "dki", "di", "daerah", "khusus", "ibukota", "istimewa"}
_LOWER = {c.lower(): c for c in CITIES}


def standardize_city(x, cutoff: float = 0.85) -> str | None:
    """Return the canonical city name, or None when not confident (never guesses wildly)."""
    if is_blank(x):
        return None
    toks = [_EXPAND.get(t, t) for t in re.sub(r"[^a-z ]", " ", str(x).lower()).split() if t not in _DROP]
    s = " ".join(toks)
    if s in ALIASES:
        return ALIASES[s]
    if s in _LOWER:
        return _LOWER[s]
    hit = get_close_matches(s, list(_LOWER), n=1, cutoff=cutoff)
    return _LOWER[hit[0]] if hit else None
