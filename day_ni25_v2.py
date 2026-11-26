# DAY dict for the ni25 V2 entry: Wednesday 25 November 2026
# (news-image-20261125). V2 = v1 data + the F1–F5 fix package from
# ni25-deep-reanalysis.md (approved by Apih 2026-11-26 20:37 WIB):
# - F1 timeline is all real UTC clock times (00:18 Shenzhou lift-off,
#   corroborated by dev-board ranks 1/3/6; 03:56 docking and 06:30
#   Cartagena announcement from the verified research notes). The
#   NIGHT/EARLY/DAY/LATE label segments are dropped, never re-timed.
# - F2 two briefs added for the region floor: Paraná storms, Brazil
#   (AP; carried by dev-board #2/#4) and Sydney inflation 4.9% (ABS;
#   carried by #2/#4/#6). 39 stories, LAT AMERICA 2 · OCEANIA 2.
# - F3 tariffs pill "17% ON INDIA" -> "UP TO 20%" (the field's framing;
#   the 17% India detail stays in the card body).
# - F4 Ras Tanura scene repainted as a refinery silhouette (builder v7
#   "refinery" painter); card text unchanged.
# - F5 brief-source audit: the morning research record supports no
#   renames — most briefs genuinely are Reuters-led — so no source was
#   changed. No invented attributions.
# Built from the verified analysis brief
# (ni25-analysis-brief.md) plus spot web verification 2026-11-26:
# - Shenzhou-24 docked 03:56 UTC (11:56 Beijing), NOT 09:56 PKT as the
#   brief had it; astronaut Muhammad Zeeshan Ali named (Xinhua/CMSA,
#   Reuters, Aviation Week, NASASpaceFlight).
# - Ras Tanura: Reuters — Saree claims fires; coalition says 4 drones
#   downed, no hit confirmed; NASA imagery via Reuters shows smoke over
#   ~600 sq km. Stays CLAIM, headline says "claim". Fix pass: the card
#   summary now carries BOTH sides explicitly (Houthi claim + Saudi
#   intercept claim, each attributed, neither settled).
# - Fix pass (field-dissection gaps G1/G3/G7/G8): date-check expanded to
#   9 exclusions + Thanksgiving not-yet, days grouped and re-verified —
#   Benghazi corvette was Sun 22 (23 Nov is a Monday; "Sun 23" in the
#   brief/checklist is calendrically impossible; ni24 v5 also used 22).
#   Dell demoted from card 9 + the numbers strip to a brief (G8 trap);
#   the tariffs brief is promoted to card 9 (ship scene, REPORTED).
#   Pope Leo was already card 11 — G7 satisfied as a card, not a brief.
# - Cartagena: AP — all hostages rescued early Wed, president announced
#   06:30 UTC; ~30 taken Tue, 10 freed Tue; 1 captor killed, 4 held.
# - Cairo: AP/CNN — tanker crash on the Ring Road, Warraq/Giza, Wed
#   evening; 31 dead, 21 hurt, 27 vehicles burned. CONFIRMED.
# Layout: v6/v7 — hero + 2 leads + 5 + 5 = 13 illustrated cards, numbers as
# a horizontal strip, date-check box carries the tier definitions.
# 39 stories: 13 cards + 26 briefs. Regions: EUROPE 8 · MIDDLE EAST 4 ·
# AFRICA 4 · E ASIA 5 · S ASIA 2 · SE ASIA 2 · N AMERICA 8 · LAT AMERICA 2 ·
# OCEANIA 2 · WORLD 2 = 39. Fields (19, counted from the per-story field
# tags): war, shipping, energy, diplomacy, space, markets, economy, trade,
# business, tech & AI, cyber, crime, law & courts, labour, disasters,
# climate, sport, culture & society, aviation.
DAY = {
    "date_line": "Wednesday 25 November 2026",
    "date_short": "Wednesday 25 November",
    "story_count": 39,
    "region_count": 10,
    "field_count": 19,
    "kicker": "Two more tankers mined in Hormuz · Asia markets plunge · Pakistan's first astronaut at Tiangong",
    "regions": [("EUROPE", 8), ("MIDDLE EAST", 4), ("AFRICA", 4), ("E ASIA", 5), ("S ASIA", 2), ("SE ASIA", 2), ("N AMERICA", 8), ("LAT AMERICA", 2), ("OCEANIA", 2), ("WORLD", 2)],
    "timeline": [
        ("00:18", "Shenzhou lifts off"), ("03:56", "Shenzhou docks"),
        ("06:30", "Hostages freed"),
    ],
    "hero": {
        "n": 1, "loc": "Strait of Hormuz", "tag": "CLAIM", "scene": "ship",
        "cat": "Iran · Shipping", "pill": "2 MORE TANKERS",
        "head": "Two more tankers hit mines in the Strait of Hormuz",
        "sum": "IRGC says two tankers struck mines early Wednesday, a third later. No independent confirmation of the claim.",
        "src": "IRNA · Reuters",
    },
    "leads": [
        {
            "n": 2, "loc": "Ras Tanura, Saudi Arabia", "tag": "CLAIM", "scene": "refinery",
            "cat": "Saudi Arabia · Energy", "pill": "SMOKE OVER 600 KM2",
            "head": "Houthis claim Ras Tanura refinery strike",
            "sum": "Saree claims fires at the kingdom's biggest refinery. Riyadh says 4 drones were downed, no hit confirmed; satellites show smoke over 600 sq km.",
            "src": "Reuters",
        },
        {
            "n": 3, "loc": "Samara, Russia", "tag": "CONFIRMED", "scene": "drones",
            "cat": "Ukraine · War", "pill": "2 REFINERIES ABLAZE",
            "head": "Ukrainian drones set two Russian refineries ablaze",
            "sum": "Syzran and Kuibyshev refineries burn after overnight hits; one person is killed. Moscow says 145 Ukrainian drones were shot down.",
            "src": "Reuters",
        },
    ],
    "numbers": [
        ("-6.16%", "Kospi's plunge in Seoul"),
        ("600 km2", "smoke over Ras Tanura"),
        ("145", "Ukrainian drones downed"),
        ("31", "dead in Cairo tanker fire"),
        ("19", "civilians killed in Sudan"),
        ("1M", "SpaceX satellites cleared"),
    ],
    "row_b": [
        {
            "n": 4, "loc": "Cartagena", "tag": "CONFIRMED", "scene": "store",
            "cat": "Colombia · Crime", "pill": "ALL HOSTAGES FREED",
            "head": "Hostages freed in Cartagena rescue",
            "sum": "Forces storm the Éxito store; all freed, one captor killed.",
            "src": "AP · Reuters",
        },
        {
            "n": 5, "loc": "Tiangong", "tag": "OFFICIAL", "scene": "rocket",
            "cat": "China · Space", "pill": "PAKISTAN'S FIRST",
            "head": "Shenzhou-24 docks at China's station",
            "sum": "First foreigner at Tiangong: Pakistan's Zeeshan Ali.",
            "src": "Xinhua · Reuters",
        },
        {
            "n": 6, "loc": "Seoul", "tag": "CONFIRMED", "scene": "chart",
            "cat": "Asia · Markets", "pill": "KOSPI -6.16%",
            "head": "Asia markets plunge in sell-off",
            "sum": "Kospi -6.16%, Nikkei -2.78%, Taiwan ~-5%.",
            "src": "Reuters · Yonhap",
        },
        {
            "n": 7, "loc": "Sudan", "tag": "REPORTED", "scene": "drones",
            "cat": "Sudan · War", "pill": "19 DEAD",
            "head": "RSF drone strikes kill 19 in Sudan",
            "sum": "Strikes on two cities kill 19 civilians and wound 20.",
            "src": "Emergency Lawyers",
        },
        {
            "n": 8, "loc": "Canberra", "tag": "OFFICIAL", "scene": "ship",
            "cat": "Pacific · Diplomacy", "pill": "NO FOREIGN BASE",
            "head": "Solomons pick Australia in pact",
            "sum": "Canberra treaty bars any foreign base on the islands.",
            "src": "ABC · SMH",
        },
    ],
    "row_c": [
        {
            "n": 9, "loc": "USA", "tag": "REPORTED", "scene": "ship",
            "cat": "US · Trade", "pill": "UP TO 20%",
            "head": "Trump readies India, Brazil tariffs",
            "sum": "17% on India proposed; Brazil incl. 10% on aircraft.",
            "src": "Reuters",
        },
        {
            "n": 10, "loc": "Giza", "tag": "CONFIRMED", "scene": "fire",
            "cat": "Egypt · Disaster", "pill": "31 DEAD",
            "head": "Cairo tanker fire kills at least 31",
            "sum": "Ring Road tanker crash; 27 vehicles burn, 21 hurt.",
            "src": "AP · CNN",
        },
        {
            "n": 11, "loc": "Vatican", "tag": "CONFIRMED", "scene": "summit",
            "cat": "Vatican · Climate", "pill": "ON COP31",
            "head": "Pope Leo laments COP31 failure",
            "sum": "He deplores the collapse; OPEC blames the EU.",
            "src": "Reuters",
        },
        {
            "n": 12, "loc": "Gaza", "tag": "REPORTED", "scene": "drones",
            "cat": "Gaza · War", "pill": "COLONEL KILLED",
            "head": "Israel kills Hamas security chief",
            "sum": "Colonel Abuelouf is killed with his wife and two children.",
            "src": "Al Jazeera",
        },
        {
            "n": 13, "loc": "Washington", "tag": "OFFICIAL", "scene": "rocket",
            "cat": "US · Space Tech", "pill": "1M SATELLITES",
            "head": "FCC clears SpaceX satellite plan",
            "sum": "Orbital data centres: up to 1M approved.",
            "src": "FCC",
        },
    ],
    # briefs: (n, code, text, source, tier) — tier C = 2+ outlets,
    # O = on the record, R = single outlet, CL = one side's account.
    "also": [
        (14, "RUS", "Lukoil sells foreign assets to Boehly group", "Reuters", "C"),
        (15, "BGD", "Bangladesh garment wage +36%: $139", "Reuters", "R"),
        (16, "POL", "Poland pushes for permanent US troops", "Reuters", "R"),
        (17, "USA", "1Password breach exposed emails", "1Password", "O"),
        (18, "USA", "Macy's parade postponed over storm fears", "AP", "R"),
        (19, "USA", "Iowa town evacuated ahead of chemical burn", "AP", "R"),
        (20, "UKR", "Ukraine to get Gripen jets from January", "Reuters", "C"),
        (21, "UKR", "Russian strikes kill 2 in Odesa overnight", "Reuters", "C"),
        (22, "HKG", "Hong Kong marks Tai Po fire anniversary", "AP", "R"),
        (23, "ISR", "Judges urge dropping a Netanyahu case", "Reuters", "C"),
        (24, "NGA", "Nigeria seizes $200m of meth, arrests five", "Reuters", "R"),
        (25, "NGA", "Militants kill at least 30 in Niger region", "AP", "R"),
        (26, "GBR", "Duran Duran guitarist Andy Taylor dies, 65", "BBC", "C"),
        (27, "ITA", "Sinner faces long layoff after knee surgery", "Reuters", "R"),
        (28, "USA", "Lakers beat Jazz as Doncic scores 28", "ESPN", "C"),
        (29, "CHN", "China: death for leaking 100+ secrets", "Reuters", "R"),
        (30, "MYS", "Malaysia regulator sues Google for $146m", "Reuters", "R"),
        (31, "MYS", "Malaysia Aviation orders 10 Dreamliners", "Reuters", "R"),
        (32, "MKT", "Anthropic IPO slumps on costs, cheap AI", "Reuters", "R"),
        (33, "MKT", "S&P puts Nvidia on negative watch", "Reuters", "R"),
        (34, "JPN", "Japan targets world's No. 3 AI spot", "Reuters", "R"),
        (35, "IND", "Flipkart CEO Krishnamurthy steps down", "Reuters", "R"),
        (36, "USA", "US growth revised up; inflation +3.8%", "Reuters", "C"),
        (37, "USA", "Dell posts record $54.9bn quarter", "Reuters", "C"),
        (38, "BRA", "Paraná storms kill 6 in Brazil", "AP", "R"),
        (39, "AUS", "Sydney inflation jumps to 4.9%", "ABS", "O"),
    ],
    "pins": [(44, 8), (42, 10), (47, 4), (13, 12), (55, 5), (61, 6), (38, 11), (68, 16), (11, 7), (39, 9), (34, 5), (40, 8), (15, 6)],
    "date_check": "Earlier news, left out — Tue 24: Huawei verdict · Dow 50,018 close · Riyadh tower strike · Senegal CAS ruling · Cartagena siege · Mon 23: Huang's Nvidia return · Sun 22: COP31 collapse · Benghazi corvette attack · Hormuz strikes Mon 23 & Tue 24 · Not yet: Thanksgiving (Thu 26)",
    "legend_tail": "HOW SURE — CONFIRMED: 2+ outlets · OFFICIAL: on the record · REPORTED: single outlet · CLAIM: one side's account · ONGOING: still developing",
    "map_note": "Scenes are drawn illustrations, not photographs.",
}
