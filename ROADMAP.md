# Roadmap

Each line is a small, self-contained change: code + test + a line in the changelog. One a day.

## Phase 1: Solid core (weeks 1–2)
- [x] Add CHANGELOG.md and a `__version__` bump routine
- [x] Landline area codes for 70 main cities, in a bundled CSV
- [x] Complete area code list (all regencies) with the regions each code covers
- [ ] Phone: detect and strip extensions (`ext. 123`, `pes. 12`)
- [ ] Phone: handle multiple numbers in one cell (`0812xxx / 0813xxx`)
- [ ] Company: more legal forms (PT PMA, Perseroda, BUMD, Firma, Persekutuan Komanditer)
- [ ] Organisation names: government bodies (`Pemkab`, `Pemkot`, `Pemprov`, `Dinas`, `Kementerian`) with a matching key
- [ ] Company: common abbreviations (`Ind.` → Indonesia, `Tek.` → Teknologi)
- [ ] Company: optional removal of generic words (`Group`, `Indonesia`) for matching
- [ ] NPWP: convert 15-digit legacy NPWP to 16-digit form (prefix 0)
- [ ] Type hints everywhere + `py.typed`
- [ ] Docstring examples tested with `pytest --doctest-modules`

## Phase 2: Regions (weeks 3–4)
- [ ] All 38 provinces with official names and aliases (`Jatim`, `DIY`, `NTB`)
- [ ] All regencies and cities (kabupaten/kota) from BPS codes, as a bundled CSV
- [ ] `standardize_province()` and `standardize_regency()`
- [ ] Return BPS region code alongside the name
- [ ] Postal code → regency lookup (sample set first)
- [ ] Disambiguate same-name places (Kabupaten vs Kota Bogor)

## Phase 3: Addresses (weeks 5–6)
- [ ] `address_key()`: Jalan/Jl./Jln., Gang/Gg., Nomor/No., Blok
- [ ] Parse RT/RW (`RT 03/RW 05`, `Rt.3 Rw.5`)
- [ ] Parse kelurahan/desa and kecamatan (`Kel.`, `Kec.`, `Ds.`)
- [ ] Split an address into street, number, RT/RW, village, district, city
- [ ] Building and kawasan names (`Gedung`, `Menara`, `Kawasan Industri`)

## Phase 4: Values (week 7)
- [ ] Rupiah parsing: `Rp1,5 jt`, `Rp 1.500.000,-`, `1.5M` → 1500000
- [ ] Indonesian dates: `17 Agustus 1945`, `17-08-45`, `Senin, 1 Jan 2027`
- [ ] Indonesian person names: titles and degrees (`Dr.`, `H.`, `S.Kom.`, `M.T.`)

## Phase 5: Make it easy to use (week 8)
- [ ] pandas accessor: `df["phone"].rapikan.phone()`
- [ ] CLI: `rapikan clean input.csv --phone col1 --city col2`
- [ ] Benchmark on a public dataset and publish the numbers
- [ ] Docs site (MkDocs + GitHub Pages)
- [ ] Release 0.2.0 on PyPI with trusted publishing
- [ ] master-data-auditor uses rapikan instead of its own helpers
