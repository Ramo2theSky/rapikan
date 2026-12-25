import pytest

from rapikan import (clean_npwp, company_key, format_npwp, format_phone, is_valid_npwp, legal_form,
                     phone_info, standardize_city)


@pytest.mark.parametrize("raw", ["PT Sinar Jaya", "P.T. Sinar Jaya", "Sinar Jaya, PT", "SINAR JAYA TBK", "PT. Sinar Jaya"])
def test_company_key(raw):
    assert company_key(raw) == "sinar jaya"


@pytest.mark.parametrize("raw,form", [("PT Sinar Jaya", "PT"), ("P.T. Sinar Jaya Tbk", "PT Tbk"),
                                      ("CV Maju Mundur", "CV"), ("PT Telkom Indonesia (Persero) Tbk", "PT (Persero) Tbk"),
                                      ("Koperasi Sejahtera", "Koperasi"), ("Toko Budi", None)])
def test_legal_form(raw, form):
    assert legal_form(raw) == form


def test_company_key_keeps_words_containing_pt_or_cv():
    assert company_key("PT Optima Cvetan") == "optima cvetan"


@pytest.mark.parametrize("raw", ["0812-3456-7890", "+62 812 3456 7890", "6281234567890", "812 3456 7890"])
def test_mobile_formats(raw):
    i = phone_info(raw)
    assert i.national == "081234567890" and i.e164 == "+6281234567890"
    assert i.kind == "mobile" and i.operator == "Telkomsel" and i.valid


def test_landline_area():
    i = phone_info("(0274) 512345")
    assert i.kind == "landline" and i.area == "Yogyakarta" and i.valid
    assert phone_info("021-5551234").area == "Jakarta"


@pytest.mark.parametrize("raw, area", [
    ("(0370) 123456", "Mataram"),
    ("0561 765432", "Pontianak"),
    ("0651-22334", "Banda Aceh"),
    ("+62 967 531234", "Jayapura"),
    ("0431 862345", "Manado"),
    ("0321 391234", "Mojokerto"),   # 4-digit code, not Surabaya's 031
])
def test_landline_outside_java(raw, area):
    i = phone_info(raw)
    assert i.kind == "landline" and i.area == area and i.valid


def test_invalid_and_blank_phone():
    assert not phone_info("021").valid
    assert phone_info(None) is None and format_phone("") is None
    assert format_phone("0812 3456 7890", style="national") == "081234567890"


def test_npwp():
    assert clean_npwp("01.234.567.8-901.234") == "012345678901234"
    assert format_npwp("012345678901234") == "01.234.567.8-901.234"
    assert is_valid_npwp("3201234567890001")
    assert not is_valid_npwp("01.234.567.8-901") and not is_valid_npwp("000000000000000")
    assert format_npwp("123") is None


@pytest.mark.parametrize("raw,city", [("Jaksel", "Jakarta Selatan"), ("Jakarta Sel.", "Jakarta Selatan"),
                                      ("DKI Jakarta Selatan", "Jakarta Selatan"), ("Kota Surabaya", "Surabaya"),
                                      ("DI Yogyakarta", "Yogyakarta"), ("Bandng", "Bandung"), ("Tangsel", "Tangerang Selatan")])
def test_city(raw, city):
    assert standardize_city(raw) == city


def test_city_does_not_guess():
    assert standardize_city("Atlantis") is None and standardize_city(None) is None


def test_area_codes_table_is_consistent():
    from rapikan.phone import AREA_CODES

    for code in AREA_CODES:
        assert code.startswith("0") and code.isdigit() and len(code) in (3, 4)
    # A 4-digit code that starts with a 3-digit one (say 0215 vs 021) would steal that city's numbers.
    three = {c for c in AREA_CODES if len(c) == 3}
    assert not [c for c in AREA_CODES if len(c) == 4 and c[:3] in three]


def test_area_code_covers_several_regencies():
    i = phone_info("(0264) 201234")
    assert i.area == "Purwakarta" and i.province == "Jawa Barat"
    assert "Kabupaten Karawang bagian timur" in i.regions
    assert "Kabupaten Purwakarta" in i.regions


def test_area_code_across_provinces():
    i = phone_info("021 5551234")
    assert i.province == "Daerah Khusus Jakarta; Jawa Barat; Banten"
    assert "Kota Tangerang Selatan" in i.regions


@pytest.mark.parametrize("raw, area", [
    ("0626 21234", "Pangururan"),
    ("0969 31234", "Wamena"),
    ("0652 21234", "Sabang"),
])
def test_small_area_codes(raw, area):
    assert phone_info(raw).area == area


def test_full_area_code_table():
    from rapikan.phone import AREA_CODES

    assert len(AREA_CODES) >= 300


def test_mobile_has_no_regions():
    i = phone_info("0812 3456 7890")
    assert i.province is None and i.regions == ()
