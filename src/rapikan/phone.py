"""Indonesian phone numbers: normalize any format and tell mobile operator or landline area."""
from __future__ import annotations

import csv
import re
from dataclasses import dataclass
from importlib.resources import files

from ._utils import is_blank

# Mobile prefixes (first 4 digits in 08xx form).
OPERATORS = {
    "Telkomsel": ["0811", "0812", "0813", "0821", "0822", "0823", "0851", "0852", "0853"],
    "Indosat": ["0814", "0815", "0816", "0855", "0856", "0857", "0858"],
    "XL": ["0817", "0818", "0819", "0859", "0877", "0878"],
    "Axis": ["0831", "0832", "0833", "0838"],
    "Tri": ["0895", "0896", "0897", "0898", "0899"],
    "Smartfren": ["0881", "0882", "0883", "0884", "0885", "0886", "0887", "0888", "0889"],
}
_PREFIX = {p: op for op, ps in OPERATORS.items() for p in ps}


def _load_area_codes() -> dict[str, str]:
    text = files("rapikan").joinpath("data/area_codes.csv").read_text(encoding="utf-8")
    return {row["code"]: row["area"] for row in csv.DictReader(text.splitlines())}


# Landline area codes, 3 or 4 digits with the leading 0 ("021", "0274").
AREA_CODES = _load_area_codes()


@dataclass(frozen=True)
class PhoneInfo:
    national: str          # 081234567890
    e164: str              # +6281234567890
    kind: str              # mobile | landline | unknown
    operator: str | None   # Telkomsel, ... for mobile
    area: str | None       # Jakarta, ... for landline
    valid: bool


def _national(x) -> str:
    d = re.sub(r"\D", "", str(x))
    if d.startswith("62"):
        d = "0" + d[2:]
    elif d and not d.startswith("0"):
        d = "0" + d
    return d


def phone_info(x) -> PhoneInfo | None:
    """'+62 812-3456-7890' -> PhoneInfo(national='081234567890', kind='mobile', operator='Telkomsel', ...)."""
    if is_blank(x):
        return None
    n = _national(x)
    e164 = "+62" + n[1:] if n else ""
    if n.startswith("08"):
        op = _PREFIX.get(n[:4])
        return PhoneInfo(n, e164, "mobile", op, None, op is not None and 10 <= len(n) <= 13)
    area = AREA_CODES.get(n[:4]) or AREA_CODES.get(n[:3])
    if area:
        return PhoneInfo(n, e164, "landline", None, area, 9 <= len(n) <= 12)
    return PhoneInfo(n, e164, "unknown", None, None, False)


def format_phone(x, style: str = "e164") -> str | None:
    """Return the number as '+6281234567890' (e164) or '081234567890' (national); None if blank."""
    info = phone_info(x)
    if info is None:
        return None
    return info.e164 if style == "e164" else info.national
