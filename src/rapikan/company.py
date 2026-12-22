"""Indonesian company names: 'P.T. Sinar Jaya, Tbk' -> legal form 'PT Tbk', key 'sinar jaya'."""
from __future__ import annotations

import re

from ._utils import is_blank

# Order matters: longer / dotted forms first.
_FORMS = [
    (r"\(?\bpersero\b\)?", "PT (Persero)"),          # 'PT Telkom Indonesia (Persero) Tbk'
    (r"\bperum\b", "Perum"),
    (r"\bp\.?\s*t\.?(?=\s|,|$)", "PT"),
    (r"\bc\.?\s*v\.?(?=\s|,|$)", "CV"),
    (r"\bu\.?\s*d\.?(?=\s|,|$)", "UD"),
    (r"\bfirma\b|\bfa\.", "Firma"),
    (r"\bkoperasi\b|\bkop\.", "Koperasi"),
    (r"\byayasan\b|\byys\.?", "Yayasan"),
]
_TBK = re.compile(r"\btbk\.?\b", re.I)


def legal_form(name) -> str | None:
    """Return the legal entity type written in a company name, e.g. 'PT', 'CV', 'PT Tbk'."""
    if is_blank(name):
        return None
    s = str(name).lower()
    form = next((label for pat, label in _FORMS if re.search(pat, s)), None)
    if _TBK.search(s):
        form = f"{form or 'PT'} Tbk"
    return form


def company_key(name) -> str:
    """A matching key without legal form, punctuation or case: 'SINAR JAYA, PT.' -> 'sinar jaya'."""
    if is_blank(name):
        return ""
    s = str(name).lower()
    for pat, _ in _FORMS:
        s = re.sub(pat, " ", s)
    s = _TBK.sub(" ", s)
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    return " ".join(s.split())
