# 05 — The Quran numerical-claims audit (rigorous statistics)

> **خلاصهٔ فارسی:** متن کامل عثمانی/حفص از منبع معتبر (quran.com API) دانلود، راستی‌آزمایی (۶۲۳۶ آیه، ۱۱۴ سوره) و با نرمال‌سازی مکتوب شمرده شد. نتیجه: از ۱۸ ادعای عددی معروف، ۵ مورد **دقیق** تأیید شد (دنیا=آخرت=۱۱۵، مجموعهٔ شیطان ۸۸، «هفت آسمان» ۷ بار، «قرآن» ۷۰ بار + شمارش ساختاری بسم‌الله) و ۱۳ مورد **بازتولید نشد** (از جمله «ماه ۱۲ بار» که واقعاً ۲۰ بار است و «روز ۳۶۵ بار» که ۲۱۷/۴۵۱ است). متن در ۵۰۰ واژهٔ پرتکرارش **۱۹۷۳ جفت هم‌شمار** دارد؛ یعنی «معجزه‌های» منتشرشده نمونهٔ ۰٫۲۵ درصدیِ یک جامعهٔ عادی تصادف‌ها هستند (سوگیری بقای ادعاها). ساخت «سرعت نور از ۳۲:۵» در همهٔ قراردادهای طبیعی ۳٫۸٪ تا ۲۵٪ خطا دارد و کد-۱۹ محصول دستکاری آیات (حذف ۹:۱۲۸-۱۲۹ توسط خلیفه) است. **هیچ کد آماریِ سنجش‌پذیری یافت نشد** — و این دربارهٔ حقیقت ایمانی متن، که عرصهٔ آمار نیست، هیچ حکمی نمی‌کند.

## Method (fully reproducible)

1. **Primary text.** The complete Uthmani-script Hafs text was fetched from
   the quran.com v4 API (`src/fetch_quran.py`) and verified: 6236 verses,
   suras 1–114, first verse 1:1, last 114:6.
2. **Documented normalization** (all bugs found during the audit were fixed
   and kept in the record — science should show its scars):
   - *Bug 1 (fixed):* Uthmani orthography writes many alefs as a superscript
     letter (U+0670, e.g. مَلَـٰٓئِكَةِ, حَيَوٰة). The first normalization
     stripped it, silently deleting letters and zeroing several counts.
     Correct treatment: **map U+0670 → ا**, because it represents the letter.
   - *Bug 2 (fixed):* the first bootstrap null mixed integer keys with
     string lookups (all counts zero → fake "all pairs equal"). Fixed and
     re-run.
   - Final convention: أ/إ/ٱ/آ/ٰ → ا; harakat/madda/waqf/tatweel stripped;
     hamza (ء) kept as a letter. 77,433 tokens, 14,877 distinct forms,
     335,112 letters (rasm convention).
3. **Counting.** Two conventions reported where they differ: substring
   (all morphological forms, e.g. ad-dunya) and exact word forms. Claims
   that depend on homographs (ملك = *king* and *angel*) are flagged as
   **not well-defined at the letter level**.

## The counts (results/quran_counts.csv)

| claim | claimed | counted | verdict |
|---|---|---|---|
| dunya (world, all forms) | 115 | **115** | **EXACT** |
| akhirah (hereafter, all forms) | 115 | **115** | **EXACT** |
| malaika (angels) | 88 | 68 | ✗ (homograph problem for singular) |
| shaytan-complex (شيطان+شياطين) | 88 | **88** | **EXACT** |
| hayat (life, rasm حَيَوٰة) | 145 | 71 | ✗ |
| mawt (death, all forms) | 145 | 87 | ✗ (bare noun: 35) |
| yawm (day, all forms) | 365 | 451 | ✗ (bare form: 217) |
| shahr (month) | 12 | 20 | ✗ |
| "seven heavens" (phrase, any order) | 7 | **7** | **EXACT** |
| Allah | 2699 | 2557 (+112 basmalas = 2669) | ✗ |
| quran (القرآن) | 70 | **70** | **EXACT** |
| qalu / qul | 332 / 332 | 250 / 294 | ✗ |
| bahr / barr (sea/land) | 32 / 13 | 40 / 19 | ✗ (and the 71% ratio game fails anyway, see below) |

## Null models (results/quran_stats.txt, figures/quran_null_distribution.png)

**Null 1 — equal-count pairs.** Among the top-500 word forms there are
**1,973 equal-count pairs** (e.g. تعبدون = كفر = 20; تعلمون = الجنة = 56).
P(a random pair collides) = 1.58%. The published "miracle pairs" (~5) are a
~0.25% sample of this ordinary collision population. Two resampling nulls
(multinomial B=400, verse-block B=200) are reported for completeness, with
the explicit caveat that both are anti-conservative for this statistic, so
the assumption-free population comparison above is the decisive one.

**Null 2 — ratio look-elsewhere.** For word-count pairs (a,b) among the
top-2000 forms, the number of pairs whose ratio a/(a+b) lands within ±1% of
0.711 (the "sea/land = 71% ocean" target) is **62,866**. The same for the
golden ratio (117,855) and for 0.5 (135,349). Choosing bahr/barr after the
fact carries no evidential weight whatsoever.

**Divisibility (code-19).** Headline counts × divisors {19, 7, 13, 29}:
5 hits observed vs 4.3 expected by chance in aggregate. The famous
"19-divisibilities" are the expected number of coincidences; and 19 itself
was chosen post-hoc — Rashad Khalifa *removed* verses 9:128–129 from the
text precisely so that 6234+112 = 6346 = 19×334 would hold, and then
claimed messenger-hood on that basis (rejected by mainstream scholarship;
he was assassinated in 1990).

**The 32:5 "speed of light" construction**
(`src/speed_of_light_claim.py`, figures/speed_of_light_claim.png). Reconstructed
under every natural choice (lunar radius mean/perigee/apogee × solar/sidereal
day × lunar/solar reckoning): the implied speed is **311,105–374,723 km/s**,
i.e. **+3.8% to +25% off c** — always high. An exact hit requires an
effective lunar radius of 343,537 km, which is *below perigee* — a distance
to nothing. The published "0.01% matches" are reverse-engineered with
additional free conventions. The verse is one of a family (22:47; 70:4 also
speaks of "fifty thousand years") about the relativity of divine time —
rhetoric, not metrology.

## What would count as a real code

A code claim would need: (i) **pre-registered** predictions (word and count
specified before counting), (ii) a null model the claim survives by many
σ, and (iii) content that is not already known. No published Quranic
numerical claim meets (i) — they are all survivor-biased selections from
~10⁸ possible word pairs, ~15k distinct forms, and an unbounded space of
"properties" (equal counts, sums, ratios, products, letter counts, gematria)
one may test after the fact.

## Respectful conclusion

This audit evaluates **statistical claims about a text**, not the text's
religious truth. Faith, text, interpretation and statistics are different
epistemic levels. Notably, many classical and modern Muslim scholars have
themselves warned against reducing revelation to numerology (the iʿjāz ʿilmī
excesses, Rashad Khalifa's movement as the extreme case): the Quran's
status does not stand or fall on word counts. Our finding — some famous
counts are exactly right (they are genuine features of the text), most do
not reproduce, and none of it is statistically surprising — is the honest,
quantitative answer to "can the text be decoded?"
