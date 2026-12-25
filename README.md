# rapikan

**Tidy up messy Indonesian data.** *Rapikan* means "tidy it up" in Indonesian.

Company names, phone numbers, tax IDs and city names in Indonesian datasets are written a hundred different ways. That breaks joins, reports and duplicate checks. `rapikan` turns them into one clean, comparable form. It has no dependencies.

```python
from rapikan import company_key, legal_form, phone_info, format_npwp, standardize_city

company_key("P.T. SINAR JAYA, Tbk")      # 'sinar jaya'
legal_form("PT Telkom Indonesia (Persero) Tbk")   # 'PT (Persero) Tbk'

phone_info("+62 857-1234-5678")
# PhoneInfo(national='085712345678', e164='+6285712345678', kind='mobile', operator='Indosat', valid=True)
phone_info("(0274) 512345").area         # 'Yogyakarta'
phone_info("(0264) 201234").regions      # ('Kabupaten Karawang bagian timur', 'Kabupaten Purwakarta')

format_npwp("012345678901234")           # '01.234.567.8-901.234'
standardize_city("Jaksel")               # 'Jakarta Selatan'
standardize_city("DKI Jakarta Sel.")     # 'Jakarta Selatan'
standardize_city("Atlantis")             # None  (never guesses wildly)
```

## Why

I hit this problem while working with real customer data as an intern at an Indonesian ICT company: the same business unit appeared under many spellings, so regional reports came out incomplete. Global libraries such as `phonenumbers` or `usaddress` don't know that "Jaksel" is a city, that "P.T." and ", Tbk" are legal forms, or that NPWP moved from 15 to 16 digits in 2024.

## What's inside

| Module | Handles |
|---|---|
| `company` | Legal forms (PT, CV, UD, Persero, Perum, Tbk, Koperasi, Yayasan) and a matching key |
| `phone` | Any format → E.164 or national; mobile operator by prefix; all 314 landline area codes with the regions they cover |
| `npwp` | 15-digit (legacy) and 16-digit NPWP: clean, structural check, format |
| `region` | City aliases and abbreviations, administrative prefixes, safe fuzzy matching |

Used in [master-data-auditor](https://github.com/Ramo2theSky/master-data-auditor), a tool that finds duplicate customers before an ERP or CRM migration.

## Install

```bash
pip install git+https://github.com/Ramo2theSky/rapikan
```

## Roadmap

See [ROADMAP.md](ROADMAP.md). Small, well-tested steps toward full coverage of Indonesian provinces, regencies and addresses. Issues and pull requests are welcome.

## Limits

- Validation is structural: a well-formed NPWP may still be unregistered.
- A landline area code tells you the service area, not the exact city. `area` is the main place a code serves; `regions` lists all of them. The table comes from [Indonesian Wikipedia](https://id.wikipedia.org/wiki/Nomor_telepon_di_Indonesia) (CC BY-SA 4.0).
- Operator prefixes reflect original allocation. Indonesia has no mobile number portability today, so this is usually right.

MIT License
