# Physics Pillars & Quran Audit

A quantitative evidence audit of the four pillars of modern physics —
**gravity, quantum mechanics, dark matter, dark energy** — plus a rigorous
statistical audit of the numerical claims made about the Quran (Hafs/Uthmani
text, counted from the primary source).

Science does not "prove" frameworks in the mathematical sense; it fails to
falsify them while alternatives die. This repository states exactly how
solid each pillar is, number by number, and exactly what the Quran text
does and does not contain statistically.

## Verdicts (details in docs/)

| pillar | status | one-line basis |
|---|---|---|
| gravity (GR) | **ESTABLISHED** | 43″/century to 10⁻²¹ strain, every test passed (Cassini 2.3×10⁻⁵, Hulse–Taylor 0.2%, GW150914, EHT) |
| quantum mechanics | **ESTABLISHED** | loophole-free Bell (Hensen 2015, BIG Bell Test 2018); electron aₑ to 0.13 ppt; open: muon g-2 |
| dark matter | **INFERRED** | Ω_c h² = 0.1200±0.0012 from CMB, ×5.5 vs baryons (BBN agrees), Bullet Cluster 8σ, flat rotation curves; LZ null (σ < 2.2×10⁻⁴⁸ cm²); identity unknown |
| dark energy | **INFERRED acceleration, OPEN microphysics** | SNe Ia (>>10σ) + BAO + CMB; DESI DR2 (14M galaxies) prefers w₀>−1, wₐ<0 at 3.1σ (BAO+CMB) / 2.8–4.2σ (with SNe); Hubble tension >5σ |
| Quran numerical claims | **NO STATISTICAL CODE DETECTED** | 5 of 18 famous counts verify exactly (dunya=akhirah=115, shaytan-complex 88, seven-heavens 7, quran 70), 13 do not reproduce; 1,973 equal-count pairs exist among the top-500 forms (published "miracles" = 0.25% survivor-biased sample); the 32:5 speed-of-light construction misses c by +3.8%…+25% under all natural conventions; code-19 is engineered (Khalifa deleted 9:128–129 to force 6346 = 19×334) |

## Repository map

- `docs/01–04` — evidence files for the four pillars (all sources in `docs/07`)
- `docs/05` — the Quran numerical audit: method, counts table, null models
- `docs/06` — the "scientific verses": an interpretive file (respectful, separate from statistics)
- `src/` — fully reproducible: `fetch_quran.py` (primary text + verified
  normalization, bugs documented), `quran_text_audit.py` (counts + null
  models + divisibility), `speed_of_light_claim.py` (parameter-sensitivity
  reconstruction), `pillars_data.py` (evidence table + 4 physics figures)
- `results/` — CSV outputs and text reports
- `figures/` — 6 figures

Run everything: `python3 src/fetch_quran.py && python3 src/quran_text_audit.py && python3 src/speed_of_light_claim.py && python3 src/pillars_data.py`

Persian summary (the author's language): see `README.fa.md`.

License: MIT. The Quran text is public domain (Uthmani script, Hafs riwayah,
via the quran.com API). This repository judges statistical claims about a
text — not anyone's faith.
