# Changelog

All notable changes to this project are listed here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- `phone_info()` now knows all 314 landline area codes in Indonesia, loaded from `data/area_codes.csv`.
- `PhoneInfo.province` and `PhoneInfo.regions`: which province and which regencies or cities a landline code covers (0264 covers Purwakarta and eastern Karawang).
- `scripts/build_area_codes.py` rebuilds the table from Indonesian Wikipedia.

### Changed
- Minimum Python version is now 3.10. CI tests on 3.10 and 3.13.
- The version number now lives only in `src/rapikan/__init__.py`.

## [0.1.0] - 2026-12-22

### Added
- `company_key()` and `legal_form()`: normalize company names and detect legal forms (PT, CV, Tbk, Koperasi, Yayasan).
- `format_phone()` and `phone_info()`: clean Indonesian phone numbers into +62 format and tell mobile from landline.
- `clean_npwp()`, `format_npwp()` and `is_valid_npwp()`: tidy and check NPWP tax IDs.
- `standardize_city()`: map city name variants and abbreviations to one official name.

[Unreleased]: https://github.com/Ramo2theSky/rapikan/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/Ramo2theSky/rapikan/releases/tag/v0.1.0
