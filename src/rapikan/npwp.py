"""NPWP (Indonesian tax ID): 15-digit legacy format and the 16-digit format used since 2024."""
from __future__ import annotations

import re

from ._utils import is_blank


def clean_npwp(x) -> str:
    return "" if is_blank(x) else re.sub(r"\D", "", str(x))


def is_valid_npwp(x) -> bool:
    """Structural check only: 15 or 16 digits, not all the same digit. It cannot prove the ID is registered."""
    d = clean_npwp(x)
    return len(d) in (15, 16) and len(set(d)) > 1


def format_npwp(x) -> str | None:
    """15 digits -> '01.234.567.8-901.234'; 16 digits are returned as plain digits; invalid -> None."""
    d = clean_npwp(x)
    if not is_valid_npwp(d):
        return None
    if len(d) == 15:
        return f"{d[:2]}.{d[2:5]}.{d[5:8]}.{d[8]}-{d[9:12]}.{d[12:]}"
    return d
