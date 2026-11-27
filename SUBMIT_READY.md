# SUBMIT_READY — news-image-20261127 (spec untuk builder)

> Bounty: make.fun `news-image-20261127` — "Sum up 27 November's world news in one image", $100, ranked/AI-judged, program/v1, FREE (entry_fee null).
> Buka: 27 Nov 2026 00:00 UTC (07:00 WIB). Tutup: 29 Nov 2026 00:00 UTC (29 Nov 07:00 WIB). Hasil: 13 Des 2026. Blind round 1 cutoff ~12:00 UTC 27 Nov (19:00 WIB 27 Nov) — submit pagi ini masuk round 1.
> Riset: lihat `RESEARCH.md` di folder ini (50 cerita terverifikasi, 10 region, KPI + timeline UTC). JANGAN tambah cerita/angka dari luar file itu tanpa verifikasi ulang via search.
> LARANGAN KERAS: **JANGAN PERNAH copy `main.py` dari bounty sebelumnya** (news-image-20261123/24/25, atau bounty lain). Tulis `main.py` Python stdlib-only DARI NOL berdasarkan spec di bawah. JANGAN buka `main.py` bounty sebelumnya. JANGAN sentuh folder bounty lain. Cerita 27 Nov = peristiwa yang terjadi / pertama kali dilaporkan 27 Nov 2026 di zona waktu mana pun (RULES kit); cerita bertanggal 26 Nov WAJIB dilabeli `(26 Nov)` dan jumlahnya ≤10 dari 50.

## 1. IDENTITAS & JUDUL ENTRY
- **Masthead (nama koran, BARU):** `The Friday Globe`
- **Dateline:** `FRIDAY 27 NOVEMBER 2026` (27 Nov 2026 memang hari Jumat — 25 Nov 2026 hari Rabu, terverifikasi)
- **Judul entry (untuk form submit):** `The Friday Globe — 50 stories, 10 regions, 12 drawn scenes — Friday 27 November 2026` (sesuaikan dengan 3 lead terkuat setelah riset final, max 200 karakter)
- **Tagline di bawah masthead:** `50 STORIES · 10 REGIONS · 12 DRAWN SCENES · ALL DATED 27 NOVEMBER 2026`
- **Harga bounty di gambar:** jangan tulis nominal hadiah di gambar.

## 2. FORMAT OUTPUT
- **Ukuran:** koran front page **1024 × 1024 px**, satu gambar PNG.
- **Output:** ke `$MAKEFUN_OUTPUT_DIR/entry.png` bila env itu di-set; bila tidak, ke `/output/entry.png` (konvensi starter kit — JANGAN default ke folder lokal, karena di container grader /bot read-only). Nama file `entry.png`.
- **Determinisme:** 2x run harus byte-identik. Tanpa `random` tanpa seed, tanpa waktu sistem, tanpa dict ordering tak stabil, tanpa font yang bergantung mesin (gambar teks dengan font bitmap 5x7 yang ditulis sendiri di main.py — JANGAN pakai PIL, JANGAN pakai font sistem). Semua teks & angka hardcode dari RESEARCH.md — TIDAK ada fetch jaringan saat run.
- **Teknologi:** Python stdlib-only (`main.py` dari nol). Encoder PNG ditulis sendiri (zlib + struct, filter per baris). Render teks via font bitmap internal + primitif vektor (kotak, lingkaran, garis, poligon).
- **Keterbacaan adalah kriteria juri:** teks terkecil minimal ~11 px pada 1024 px; kontras tinggi (tinta hitam di kertas putih/krem); jangan menumpuk teks hingga tak terbaca. Tiap cerita non-lead cukup 1 baris judul + 1 baris fakta pendek.
- **Palet:** kertas putih gading (#FDFBF5), tinta hitam (#111111), aksen merah bata untuk masthead/kicker (#9B1C1C), biru navy untuk KPI bar (#14264A), abu-abu untuk garis pemisah. Gaya: koran broadsheet klasik, huruf serif untuk judul (simulasikan serif dengan font bitmap tebal), sans-serif kecil untuk label.

## 3. LAYOUT 1024×1024 (koordinat final — semua blok ada)
1. **Masthead (y 0–92):** `The Friday Globe` besar scale-7, tengah (y6); dateline kiri/kanan scale-2 di y60 (`FRIDAY 27 NOVEMBER 2026` / `50 STORIES · 10 REGIONS`); tagline tengah y76; garis tebal y86 + tipis y90.
2. **KPI / Market & Indicators Bar (y 94–148):** bar navy full-bleed, teks putih 2 baris (lihat §4b).
3. **Lead stories — 3 kolom (y 154–370):** kicker y156, headline scale-2 (2 baris), dek scale-1, drawn scene 317×130 (y228–358), `HOW SURE: HIGH` y364.
4. **Drawn scenes strip (y 376–450):** header `THE DAY IN PICTURES` y376; 9 scene kecil 104×62 (y388–450).
5. **Kolom cerita per region (y 456–828):** 3 kolom (NA+LATAM+EUR / ME+AFR+SA / EA+SEA+OCE+GLO); header region merah tebal; tiap cerita 2 baris scale-1 (judul tinta, fakta abu-abu); line-height 8 px.
6. **Peta dunia (y 832–930, kiri):** outline benua poligon, 10 titik + label region.
7. **UTC timeline (y 832–930, kanan):** header + 5 entri terverifikasi + penutup.
8. **Footer (y 936–980):** garis y936; sumber y944; `50 stories · 10 regions · 12 drawn scenes` y958; `The Friday Globe - 27 Nov 2026` y972.
9. **TIDAK ADA DATE CHECK box.**

## 4. DAFTAR 50 CERITA FINAL (VERBATIM — judul ≤52 karakter incl. label `(26 Nov)`; fakta ≤52 karakter incl. tag `[MEDIUM]`/`[CLAIMED]`; cerita HIGH tanpa tag = default)
Konvensi: judul + ` (26 Nov)` bila bertanggal 26 Nov; fakta + ` [MEDIUM]`/` [CLAIMED]` bila bukan HIGH. Region ditunjukkan header kolom, bukan per cerita.

### NORTH AMERICA — 5
1. `Thanksgiving storm blacks out 500k+ homes (26 Nov)` — `Storm lashes East Coast; flights axed.` [HIGH]
2. `Bears stun Lions 39-35 on Thanksgiving (26 Nov)` — `Williams to Odunze, TD with 3 seconds left.` [HIGH]
3. `Trump demands probe of 'fake' GDP (26 Nov)` — `Q3 growth revised to 4.3%; no proof of fraud.` [HIGH]
4. `Musk: every US child gets two SpaceX shares` — `Share giveaway announced on Thanksgiving eve.` [HIGH]
5. `Black Friday: US markets reopen half-day` — `Stocks trade until 1pm ET after closure. [MEDIUM]`

### LATIN AMERICA — 5
6. `Colombia marks 10 years since FARC deal (26 Nov)` — `Church vows role as conflict returns. [MEDIUM]`
7. `Venezuela signs $400M deal with Shell (26 Nov)` — `State oil firm signs $400M service order. [MEDIUM]`
8. `Brazil budget panel cuts US$370M (26 Nov)` — `Cuts fund amendments; third from health. [MEDIUM]`
9. `Mexico president blasts DEA tip lines (26 Nov)` — `President: US 'not fighting fentanyl'. [MEDIUM]`
10. `Venezuela reveals public debt $237.5B (26 Nov)` — `Regime report puts public debt at $237.5B. [MEDIUM]`

### EUROPE — 5
11. `Depardieu to stand trial for alleged rape` — `French court orders trial over 2018 claim.` [HIGH]
12. `Diesel tanker capsizes off Ibiza, 1 dead` — `Med Emre carried 7,000t diesel; spill plan on.` [HIGH]
13. `UK net migration falls to 77,000` — `Lowest since 1997; 738k in, 661k out.` [HIGH]
14. `EU leaders fail on budget, Ukraine loan (26 Nov)` — `12 hours of talks end without a deal.` [HIGH]
15. `Germany arrests 2 Iraqis over synagogue plot` — `Two held over alleged synagogue attack plot. [MEDIUM]`

### MIDDLE EAST — 5
16. `Iranian drone kills 2 Italians in Kuwait` — `Kuwait blames Iranian drone; Iran denies role.` [HIGH]
17. `Hamas weighs reply as Israel kills 10 in Gaza` — `Reuters: Hamas weighs reply to deadly strikes.` [HIGH]
18. `Projectile hits Jazan refinery; 1 killed (26 Nov)` — `Fire halts some Aramco ops; Houthis blamed.` [HIGH]
19. `Iraq raises oil exports to 3.6M bpd` — `Iraq lifts exports to 3.6M barrels a day. [MEDIUM]`
20. `Israel kills 9 in Gaza, incl. minister (26 Nov)` — `Strike hits Deir al-Balah flat; wife also killed.` [HIGH]

### AFRICA — 5
21. `DRC Ebola passes 12,000 cases (26 Nov)` — `12,021 cases; deadliest outbreak in DRC history.` [HIGH]
22. `Kenya court halts US-backed Ebola site (26 Nov)` — `Court: deal breached constitution. [MEDIUM]`
23. `DRC summons Uganda diplomat over posts (26 Nov)` — `Kinshasa protests rebel-backing posts. [MEDIUM]`
24. `Sudan army shoots down drone in S. Kordofan` — `Army claim; no independent check. [CLAIMED]`
25. `Zambia bans protest on term limits (26 Nov)` — `Protest on scrapping term limits banned. [MEDIUM]`

### SOUTH ASIA — 5
26. `India SC: judicial member needed for PMLA` — `Bench needs judicial member to confirm. [MEDIUM]`
27. `India cabinet approves Rs 11,000-crore scheme` — `Boost for construction equipment making. [MEDIUM]`
28. `Nepal to declare 3,915 missing dead (26 Nov)` — `Bhotekoshi flood missing to be declared dead.` [HIGH]
29. `Pakistan, Saudi, Turkey meet (26 Nov)` — `Ministers meet in Islamabad Nov 27-28. [MEDIUM]`
30. `SC quashes early release of ex-MP Mohan` — `Bihar move illegal; court quashes early release.` [HIGH]

### EAST ASIA — 5
31. `Hong Kong marks 1 yr since fire (26 Nov)` — `168 died; families lay flowers at Wang Fuk Court.` [HIGH]
32. `China's drones reshape Asia's militaries` — `Mint: drones reshape regional forces. [MEDIUM]`
33. `Bank of Korea hikes rate 0.25% in AI boom` — `BoK raises key rate as chip exports boom.` [HIGH]
34. `Kim vows to build more nuclear weapons` — `Kim vows more nukes; snubs Trump. [MEDIUM]`
35. `Japan's JERA in talks on data centres` — `JERA eyes data centres near Tokyo plants. [MEDIUM]`

### SOUTHEAST ASIA — 5
36. `Bogor mine toll up to 13 dead (26 Nov)` — `13 still trapped; search resumes in gold mine.` [HIGH]
37. `FT: Nvidia halts chip sales to SE Asia (26 Nov)` — `4 SE Asian states hit; Reuters unverified. [MEDIUM]`
38. `Bangkok refinery blast injures 9, 3 critical (26 Nov)` — `Blast at Bangchak refinery; evacuations. [MEDIUM]`
39. `Duterte ICC trial set to start Monday` — `Ex-president faces 85 murder counts; plea Monday.` [HIGH]
40. `FIBA Asian Qualifiers: six teams play Nov 27` — `NZ-Jordan, Australia-Iran, Phil-Syria. [MEDIUM]`

### OCEANIA — 5
41. `NZ final election results due Friday` — `~400,000 special votes decide slim majority.` [HIGH]
42. `Australia passes LNG reservation law` — `Exporters must reserve up to 20% of gas.` [HIGH]
43. `NZ-India 2nd Test starts in Christchurch` — `India seek first NZ series win in 17 yrs. [MEDIUM]`
44. `Qantas, Air NZ planes in near-miss (26 Nov)` — `Aborted landing at Sydney under probe. [MEDIUM]`
45. `Australia braces for severe bushfire season` — `Flinders Island fire burns in Tasmania. [MEDIUM]`

### GLOBAL — 5
46. `Gukesh-Sindarov Game 3 ends in 60-move draw` — `Scores level 1.5-1.5; Game 4 on Saturday.` [HIGH]
47. `Testers say Anthropic A/B tests 'Opus 5.6' (26 Nov)` — `Anthropic confirmed nothing; unconfirmed. [MEDIUM]`
48. `Claude now turns artifacts into apps` — `Claude turns artifacts into apps. [MEDIUM]`
49. `Black Friday goes global as 'Black November'` — `NZ: 1 in 3 raise sales; half no cheaper. [MEDIUM]`
50. `CPTPP, ASEAN, EU trade chiefs meet in Vietnam` — `Trade chiefs meet amid tariff rows. [MEDIUM]`

## 4b. LEAD 3 + 12 SCENES + KPI + TIMELINE (FINAL)
- **LEAD 1:** `IRANIAN DRONE KILLS TWO ITALIANS IN KUWAIT` — dek: `Kuwait blames Iranian drone; Tehran denies role` — scene: drone + Kuwait Towers + blast — HOW SURE: HIGH
- **LEAD 2:** `HAMAS WEIGHS REPLY AS ISRAEL KILLS 10 IN GAZA` — dek: `Deadly strikes test fragile ceasefire` — scene: apartment blocks + smoke — HOW SURE: HIGH
- **LEAD 3:** `DIESEL TANKER CAPSIZES OFF IBIZA, ONE DEAD` — dek: `Med Emre carried 7,000t diesel; Spain activates spill plan` — scene: capsized tanker + sea + spill slick — HOW SURE: HIGH
- **Scene kecil (9):** (4) Thanksgiving storm — awan badai + petir + tiang listrik; (5) Bears-Lions — bola football + tiang gawang; (6) Trump GDP — dokumen + kaca pembesar; (7) Gukesh — papan catur + bidak; (8) NZ election — kotak suara + surat suara; (9) Bangkok fire — kilang + api; (10) BoK hike — gedung bank + grafik naik; (11) Duterte ICC — palu hakim + gedung pengadilan; (12) FIBA — bola basket + ring.
- **KPI bar (2 baris, teks persis):**
  - Baris 1: `MARKETS — DOW 50,183 +0.3% · S&P 7,183 -0.3% · NASDAQ 23,586 -0.6% · NIKKEI 57,499 +0.9% · HANG SENG 22,227 +1.2% · DAX 25,180 +1.9% · CAC 8,111 +1.6%`
  - Baris 2: `GOLD $3,566 +0.9% · BRENT $96.53 +2.0% · WTI $84.91 +1.5% · BTC $60,766 · Q3 GDP 4.3% · US: 25 NOV CLOSES · ASIA/EUROPE: 26 NOV`
  - (Semua angka terverifikasi silang; Kospi + gas alam DIBUANG karena konflik sumber. Pakai `-` ASCII, bukan `−`; `·` = titik tengah.)
- **Timeline UTC (5 entri + penutup):**
  - `01:00 — NZ final election results released`
  - `01:20 — Chiefs-Bills kickoff, Buffalo`
  - `06:00 — FIBA: New Zealand vs Jordan tip-off`
  - `09:00 — FIBA: Australia vs Iran tip-off`
  - `12:00 — FIBA: Philippines vs Syria tip-off`
  - `27 NOV — All other stories dated 27 Nov; (26 Nov) where marked`
- **Judul entry:** `Friday 27 November 2026: 50 stories, 10 regions, 12 drawn scenes — Kuwait drone kills 2 Italians, Gaza strikes, Ibiza tanker`

## 5. ATURAN TEKS & ANGKA (ANTI-HALUSINASI)
- Pakai HANYA angka di RESEARCH.md dan KPI bar. JANGAN inventarisasi angka lain.
- Klaim sepihak tulis sebagai klaim (`Iran denies…`, `X claims…`) — JANGAN tulis sebagai fakta.
- Peristiwa 26 Nov HARUS diberi label `(26 Nov)` di gambar.
- Ejaan: pakai koma desimal gaya Inggris di gambar (`6.2%`, `$93.53`) karena ini koran berbahasa Inggris.
- Tidak ada klaim jam selain timeline §3.7. Tidak ada nama orang yang tidak ada di RESEARCH.md. Tidak ada kutipan yang tidak ada di RESEARCH.md.
- JANGAN daur ulang cerita bounty hari lain (25 Nov: tarif AS, Shenzhou-24, Kospi −6.2%, Ramaphosa, dsb. — itu berita 25 Nov, BUKAN 27 Nov).

## 6. CHECKLIST BUILDER (gate sebelum serah ke submission manager)
- [ ] `main.py` ditulis dari nol, stdlib-only, tanpa membuka/menyalin `main.py` bounty lama
- [ ] Output 1024×1024 PNG ≤1 MiB, deterministik (2x run byte-identik — buktikan dengan hash)
- [ ] 50 cerita lengkap, 10 region, 12 drawn scenes, peta, timeline UTC, KPI bar, footer sumber
- [ ] TIDAK ada DATE CHECK box; masthead `The Friday Globe`; dateline `FRIDAY 27 NOVEMBER 2026`
- [ ] Semua angka = RESEARCH.md; semua label `(26 Nov)` terpasang; semua klaim berlabel CLAIMED/MEDIUM
- [ ] Kit check + grade-local; target reproduces ≥60% (target ~87% seperti 20261125)
- [ ] Safety gate: scan bundle untuk EOA private key + API key = 0 match (WAJIB sebelum submit)
- [ ] Submit LANGSUNG begitu gate lolos (blanket approval Geng 19 Nov 07:34 WIB + kata "Ikut" 27 Nov 05:15 WIB); verifikasi via GET /api/submissions/<id>; catat di `~/workspace/makefun/SUBMISSIONS.md`
- [ ] JANGAN sentuh / JANGAN submit bounty lain dari pekerjaan ini
