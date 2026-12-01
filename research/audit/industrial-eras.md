# Fact-check audit: `src/data/industrialErasData.ts`

Audited 2026-11-30. Read-only audit, no source code was changed. The four eras hold 60 `workforcePrevalence` entries, and every entry was reviewed. Web verification was done for the headline claims marked with a URL. The other verdicts rest on the known contents and structure of the cited works and of census and BLS series. Each of those rows is marked "not web-verified" and should be confirmed against IPUMS or BLS before it is republished.

## 1. Summary by field

| Field | Verdict | Count | Replacement / action |
|---|---|---|---|
| `timeframe` (4 eras) | VERIFIED as convention (3), CONTESTED (1) | 4 | Keep the dates, add a note that they are a convention and cite the source of each (see section 4). |
| `coreTechnologies` | VERIFIED (inventors and devices exist, dates fine) | ~20 | Add invention years. |
| `keyQuote` (Carlyle 1829) | VERIFIED, with the second sentence paraphrased | 1+ | Quote the exact text from *Signs of the Times*, or mark it as a paraphrase. |
| `macroMetrics.capitalIntensity` | INVENTED (ordinal label with no method) | 4 | Drop it, or use capital/labour ratios (Feinstein for UK, BEA fixed assets for US). |
| `macroMetrics.diffusionSpeedYears` | INVENTED / UNVERIFIABLE | 4 | Use Comin & Hobijn CHAT adoption lags (https://www.nber.org/papers/w15319), or drop it. |
| `macroMetrics.polanyiParadoxStatus`, displaced/ascendant tiers | Interpretive prose | 4 | Label it as editorial interpretation. |
| `dexterityLevel` / `cognitiveLoad` (Low/Moderate/High) | INVENTED (no method) | ~60 each | Use O*NET Abilities (Manual Dexterity, Finger Dexterity) and Work Activities (Analyzing Data, Thinking Creatively). Map historical occupations to modern SOC codes through a crosswalk and label the result "modern analogue". |
| `physicalLoadShift` (transitions) | INVENTED | 5+ | Use the O*NET "Performing General Physical Activities" and "Handling and Moving Objects" importance scores, or the DOT (1977) "Strength" rating for mid-century jobs. |
| Routine vs non-routine framing | No measure given | — | Use the Autor-Levy-Murnane (2003) task measures and Autor-Dorn RTI scores (https://www.ddorn.net/data.htm). |
| `workforcePrevalence.percentage` | INVENTED (60/60) | 60 | No denominator is stated, and the percentages are often inconsistent with the stated counts (see section 2). Drop them, or compute a share of a named denominator from IPUMS. |
| `workforcePrevalence.populationDescription` counts | VERIFIED/approx 4, WRONG 5, UNVERIFIABLE 22, INVENTED 29 | 60 | US 1850-1950: IPUMS USA OCC1950 (https://usa.ipums.org). UK 1851-1911: I-CeM (https://www.essex.ac.uk/research-projects/integrated-census-microdata). US 1999+: BLS OES/OEWS (https://www.bls.gov/oes/). Before 1841: label as scholarly estimates and name the author. |
| `censusSource` | Real work, misapplied: ~45. Invented source names: ~12. Anachronistic: 2 | 60 | Cite a table or page, or say "estimate, method X". |
| `historicalContext` / `scholarNote` | Mostly plausible; 6 factual errors found (section 3) | ~120 | Correct the errors. Add citations with page numbers. |
| `losers/winners.historicalIncident` | Mixed | — | Example: "Hyperscalers >$200B capex/yr" is roughly right for 2024 (MSFT+GOOGL+AMZN+META ≈ $230B) and understates 2025. Add the year and cite the 10-K filings. |

## 2. workforcePrevalence entries

Legend: **V** = verified/approximately supported, **W** = wrong, **U** = unverifiable, **I** = invented (no such source or count exists).

Systemic problem: `percentage` never names its denominator. Where the count and the percentage can be cross-checked, they disagree. For example, drafters: 1.5% of the ~100M US workforce in 1980 would be ~1.5M people, not 340k. Bank tellers: 2.8% of ~107M would be ~3M, not 480k. A real census series does not appear in **any** entry with a table reference.

| # | Skill | App claim | Cited source | Finding | Verdict | URL |
|---|---|---|---|---|---|---|
| 1 | Handloom weaving | ~240,000, "1820 British Census", 12.5% of manufacturing | Parliamentary Returns / Allen (2009) | The **240k peak in 1820 is Allen's estimate** (Table 1, drawing on Bythell 1969). **There was no 1820 census.** The UK censuses were 1801/1811/1821, and occupational detail began in 1841. The 12.5% figure is unsourced. Allen's figure is in his 2016/17 working paper, not his 2009 book. | W (source) / V (count) | https://ora.ox.ac.uk/objects/uuid:91793a57-9a64-47cc-8b57-189f1c775939 |
| 2 | Drop-spindle spinning | ~1.1M, 18% of female rural labour | Eden 1797 / Goldin & Sokoloff 1982 | Goldin & Sokoloff (1982) is about women and children in **US** northeastern manufacturing, not British spinners. Eden gives no such count. Also, spinners c.1775 used the spinning wheel more than the drop spindle. | I | https://www.jstor.org/stable/2120738 |
| 3 | Cloth cropping | ~5,000 "guild" shearers, 0.6% | Yorkshire Cloth Returns / Thompson 1963 | Thompson discusses croppers numbering a few thousand in the West Riding, so the count is plausible in order of magnitude. Croppers were not a guild. "Yorkshire Woollen Cloth Returns" are milling statistics, not counts of croppers. | U | — |
| 4 | Charcoal bloomery forging | ~15,000, peak c.1780 | "Allen (2009) British Metallurgical Surveys" | **Anachronism.** British bloomeries had largely given way to the blast-furnace/finery process by the 17th century, so c.1780 charcoal iron came from finery forges. "British Metallurgical Surveys" is not a real source. | W / I | — |
| 5 | Sickle & flail | 35%, ~400,000 | Hobsbawm & Rudé 1969 / Poor Law records | The book exists and covers the Swing riots (1830 date correct). No count of "flail-dependent" labourers exists. 35% has no denominator. | I | — |
| 6 | Blacksmith → toolmaking | 35,000 | Rolt 1965 / "British Machine Trades Review" | Rolt's *Tools for the Job* is real. The "Review" source is not identifiable. | I | — |
| 7 | Millwright → steam engineering | 8,000, "3x wages" | Musson & Robinson 1969 | The book is real. No such count. | U | — |
| 8 | Patternmaking | 12,000 | Landes 1969 | Landes gives no such count. | I | — |
| 9 | Canal → steam packet | 22,000 | "Crafts (1985) British Transport Estimates" | Crafts (1985) is about macro growth and has no transport employment series. | I | — |
| 10 | Bleaching/dyeing | 10,500 | Mokyr 2009 | No such count. | I | — |
| 11 | Boiler stoking | 45,000 "certified" stokers, c.1845 | von Tunzelmann 1978 | No certification of stokers existed in 1845. Von Tunzelmann counts horsepower, not stokers. | I | — |
| 12 | Loom overlookers | 28,000 | Lazonick 1979 | Lazonick (1979) is about the self-acting **mule** (spinning), not weaving overlookers. Countable from the 1851 census through I-CeM. | U (fixable) | — |
| 13 | Puddling | 18,000, c.1850 | Hyde 1977 / BITA | The British Iron Trade Association was founded in 1876, so it cannot source an 1850 count. The number is plausible but needs I-CeM 1851. | U | — |
| 14 | Railway surveying | 4,500 | Simmons 1991 | No count. | I | — |
| 15 | Factory timekeeping | 9,000 | Thompson 1967 | Thompson's essay has no counts. | I | — |
| 16 | Horse drayage | 130,000 "in NYC and Chicago alone", 4.5% | US Census 1900 / Gordon 2016 | The 1900 census reports draymen/teamsters nationally (several hundred thousand). The NYC+Chicago figure is unsupported. Use IPUMS 1900 OCC1950 "truck and tractor drivers / teamsters" by city. | U | https://usa.ipums.org |
| 17 | "Manual Linotype & hand compositor" | 60,000 ITU | ITU / Kalleberg 1987 | **Contradiction:** the Linotype (Mergenthaler, 1886) is the machine that displaced hand compositors. Count not sourced. | W (label) / U | — |
| 18 | Cooperage | 50,000 | Coopers' Union / Montgomery 1979 | Countable in the 1880/1900 census through IPUMS. Not verified. | U | — |
| 19 | Ice harvesting | 90,000 | Mowery & Rosenberg 1989 | The ~90,000 figure for the 1880s US ice trade circulates widely in popular histories. Mowery & Rosenberg is not its source. | V(approx)/W(source) | — |
| 20 | Morse keying | 35,000, c.1905 | Standage 1998 | Standage gives no US count. Census telegraph operators are available through IPUMS. | U | — |
| 21 | Tool & die | 65,000 | Nelson 1995 | No count. | I | — |
| 22 | Steam → diesel engineer | 40,000, c.1925 | ICC / Schivelbusch 1986 | ICC statistics do count engineers, but the total was larger (~70-90k). Schivelbusch covers 19th-century perception, not dieselisation. Not web-verified. | U | — |
| 23 | Comptometer operator | 180,000, 1920 | Census / Braverman | The 1920 census has **no comptometer occupation**. The count is invented. | I | — |
| 24 | Coachbuilder → body fitter | 120,000 "Detroit" | Womack et al. 1990 | Womack is about 1980s lean production. | I | — |
| 25 | PBX operators | 230,000, 3.8% of working women | AT&T / "Greenwald 2002" | The 1920 census counts ≈178-190k telephone operators, against ~8.3M employed women (≈2.2%). The app overstates both figures. Author/year not identifiable (possibly Venus Green 2001). Not web-verified; check IPUMS. | W | https://usa.ipums.org |
| 26 | Electrical lineman | 45,000 | IBEW / Hughes 1983 | Countable in census (1910). | U | — |
| 27 | Assembly line | 850,000, 6.5% | Meyer 1981 / BLS | No such census category. Meyer covers Ford only. 6.5% of a ~45M workforce would be ~3M, so the figures disagree. | I | — |
| 28 | Chemical reactor tech | 25,000 | Smil 2001 | No count. | I | — |
| 29 | Time-study engineer | 12,000 "certified" | Aitken 1960 | Aitken's book is a case study of one arsenal (Watertown). | I | — |
| 30 | Auto mechanics | 165,000, 1930 | Flink / Census of Business | The 1930 census has "mechanics (auto)", which is countable and likely larger. | U | — |
| 31 | Typing pool | 2.4M typists, 8.5% of working women, 1970 | BLS 1970 / Zuboff | The 1970 census lists ~1.0M typists (secretaries ~2.9M, stenographers ~0.1M separately). Even 2.4M / ~29.7M employed women gives ≈8.1%. Not web-verified. Use IPUMS 1970 OCC. | W | https://usa.ipums.org |
| 32 | Manual drafting | 340,000, 1.5% | BLS OOH / Salzman 1989 | The count is roughly consistent with BLS drafter employment in the 1980s. The percentage is inconsistent with it. | V(count)/W(%) | https://www.bls.gov/ooh/ |
| 33 | Darkroom processing | 85,000 | PMA / Christensen 1997 | Christensen has no such count. BLS "photographic process workers" exists. | U | — |
| 34 | Auto spot-welding | 160,000 | Acemoglu & Restrepo 2020 / UAW | A&R use IFR robot counts. They give no welder count. | I | — |
| 35 | Bank tellers | 480,000, 1985 | Fed Bulletin / Bessen 2015 | Bessen documents teller employment of ~0.5M rising after ATMs, so the count is approximately right. The 2.8% does not match. Source should be BLS/Census. | V(count)/W(%) | https://www.imf.org/external/pubs/ft/fandd/2015/03/bessen.htm |
| 36 | CAD/BIM modelers | 410,000 "worldwide" | AIA / Tombesi | There is no worldwide census of CAD/BIM modelers. | I | — |
| 37 | Bookkeeper → ERP analyst | 1.8M | Levy & Murnane 2004 | No such count in the book. | I | — |
| 38 | Desktop publishing | 260,000 | AIGA / Lupton | The AIGA Design Census began in 2017. | W (anachronism) | — |
| 39 | Lathe → CNC | 190,000 | NTMA / Noble 1984 | BLS OES has CNC operators and programmers (1999+). Not verified. | U | https://www.bls.gov/oes/ |
| 40 | Travel agents | 130,000, "-60% by 2010" | ASTA / Bakos | BLS travel agents ≈ 120-130k in the 1990s, falling to ~80k by 2010 (~-40%). Not web-verified. | U (likely W on the decline) | https://www.bls.gov/oes/ |
| 41 | Full-stack SWE | 3.1M global 2005, 28M 2024 | Evans Data / BLS | Evans Data reported ~27-28M developers in 2024. The 2005 figure is unverified and Evans' mid-2000s estimates were much higher than 3.1M. | U / partial | — |
| 42 | DBAs | 320,000 global | Haigh / Oracle | No global count. | I | — |
| 43 | Photolithography | 110,000 | SIA / Miller 2022 | No count. | I | — |
| 44 | Network engineers | 450,000 "Cisco/Juniper certified" | Abbate 1999 / IEEE | Abbate predates the period and has no such count. | I | — |
| 45 | SEO | 580,000 | IAB / Zuboff 2019 | No count. | I | — |
| 46 | Boilerplate coding | 2.8M junior devs | Stack Overflow 2022 / Peng 2023 | The Stack Overflow survey is a sample (~70k respondents), not a population count. Peng et al. 2023 (Copilot RCT) is real. | I | — |
| 47 | Legal doc review | 180,000 | ABA / Choi 2023 | ABA counts lawyers, not doc reviewers. Choi et al. 2023 is about ChatGPT's law-school exam grades. | I | — |
| 48 | Stock illustration | 210,000 | "BLS Arts & Design Census" | No BLS product has this name. | I | — |
| 49 | BPO call centre | 4.5M global | "World Bank BPO Labor Report" | No such report is identifiable. Brynjolfsson, Li & Raymond 2023 (NBER w31161) is real. | I | https://www.nber.org/papers/w31161 |
| 50 | Medical transcription | 120,000, 2018 | BLS / Topol | BLS OES 2018 medical transcriptionists ≈ 55-60k. The app's figure is roughly double. Not web-verified. | W (likely) | https://www.bls.gov/oes/ |
| 51 | SWE → AI architect | 4.2M "directing AI agents" | Evans / Octoverse | Speculative. Nobody measures this. | I | — |
| 52 | Copywriter → curator | 310,000 | AMA / Cowen | Speculative. | I | — |
| 53 | Radiologists | ~35,000 North America | ACR / Jha & Topol 2016 | Order of magnitude right for US radiologists (~30-40k). Jha & Topol (JAMA 2016) is real. | V(approx) | — |
| 54 | Corporate attorneys | 450,000 "using legal LLMs" | ABA Tech Survey | Usage is not measured that way. | I | — |
| 55 | Educators | 3.8M K-12 **and** university, US | NCES / Bloom 1984 | NCES counts ~3.7-3.8M K-12 teachers plus ~1.5M postsecondary faculty, ≈5M total. Not web-verified. | W | https://nces.ed.gov/fastfacts/display.asp?id=28 |
| 56-60 | Agent engineering, red-teaming, synthetic bio, teleops, provenance forensics | 350k / 45k / 85k / 120k / 75k, "c.2025+" | Stanford AI Index, FMF, Nature Biotech, AVIA, C2PA | None of these bodies publishes such headcounts. These are forward-looking guesses presented as data. | I (×5) | — |

**Totals (60):** V/approx 4 (rows 19, 32, 35, 53, on count only). W 8 (rows 1, 4, 17, 25, 31, 38, 50, 55). U 18. I 30. The percentage figure is invented in all 60.

## 3. Notable factual errors in prose

1. **"Choi et al. (2023) showed LLMs passing the Uniform Bar Exam in the 90th percentile"** is misattributed. The UBE claim is from **Katz, Bommarito, Gao & Arredondo (2023)**, and the 90th percentile has since been contested (Martínez 2024: below the 69th percentile overall, ~48th on essays). Choi et al. (2023) graded ChatGPT on law-school exams (about a C+). Sources: https://law.stanford.edu/2023/04/19/gpt-4-passes-the-bar-exam-what-that-means-for-artificial-intelligence-tools-in-the-legal-industry/ , https://link.springer.com/article/10.1007/s10506-024-09396-9
2. **Ford turnover "380% per year"**: the commonly cited figure is **370% in 1913** (50,448 hires against an average workforce of 13,623). The Henry Ford museum uses both 370% and 380%. Use 370% with a citation, or cite Meyer (1981). Sources: https://www.thehenryford.org/collections/explore/articles/fords-five-dollar-day , https://ebsco.com/research-starters/history/ford-announces-five-dollar-eight-hour-workday
3. **"1820 British Census"**: no such census existed. The UK censuses were 1801, 1811 and 1821, and occupations were first recorded in detail in 1841.
4. **Charcoal bloomery c.1780**: anachronistic, as explained in row 4.
5. **"Manual Linotype & Hand-Compositor"**: the Linotype is the displacing technology, not a manual craft.
6. **"Before 1780, pressure boilers did not exist in factories"** is misleading. Newcomen and Watt engines used low-pressure boilers from 1712 onward. High-pressure steam arrived with Trevithick and Evans around 1800.
7. **Luddites "1811–1813"**: the main wave ran 1811-1813, but there was a renewed outbreak in 1816. "Ned Ludd" was a mythical figurehead. Minor.
8. **Handloom piece rates "fell over 75% by 1830" (real)**: Bythell and Lyons show a severe fall, but in nominal piece rates. A real-terms fall of more than 75% is unsupported. Restate the claim and cite it.
9. **Goldin & Sokoloff (1982)** is cited for British cottage spinners, but the paper is about the United States.
10. **AIGA Design Census** is cited for c.1998, but it began in 2017.
11. **Lazonick (1979)** is about mule spinning, but it is cited for loom overlookers.

Checked and VERIFIED: Swing riots in 1830 (Hobsbawm & Rudé 1969). Edison was a telegraph operator. Ford's $5 day in 1914. The Carlyle quote's first sentence and its *Edinburgh Review* 1829 source. Cort puddling (1783-84), Cartwright loom (1785), Arkwright water frame (1769), Hargreaves jenny (c.1764/patent 1770), Watt rotary engine (1781-82). Peng et al. 2023, Eloundou et al. 2023, Brynjolfsson et al. 2023, Jumper et al. 2021, and Amodei et al. 2016 all exist and are broadly characterised correctly.

## 4. Era boundaries

| Era | App | Assessment |
|---|---|---|
| I | c.1760-1840 | Standard convention (Ashton 1760-1830; Hobsbawm's "take-off" in the 1780s; Allen and Mokyr use c.1760/1770-1830/1850). Crafts and Harley's "slow growth" view contests the idea of a sharp break. Label it as a convention. |
| II | c.1870-1914 | Standard (Landes, Mokyr, Gordon 2016 uses 1870 as the start). Note that several app skills peak in 1920-1930 (rows 21-30), which falls outside the stated era. |
| III | c.1969-2010 | Schwab (2016) dates the third revolution to "the 1960s". 1969 matches the Industrie 4.0 convention (first PLC / ARPANET). The **2010 end date has no source**, and the 2010-2017 gap before Era IV is unexplained. Rifkin uses "Third Industrial Revolution" for a different energy/Internet concept. Contested. |
| IV | c.2017-present | Schwab dates 4IR from the early 2000s and popularised the term at Davos in 2016. 2017 (the Transformer paper) is an app choice, and the app's "AI Era" framing differs from Schwab's cyber-physical framing. The "4IR" concept itself is contested as a distinct revolution (e.g., Gordon). Label it as the app's convention. |

## 5. Recommendations

1. **Remove or quarantine all 60 `percentage` values** until each has a named denominator and a computation.
2. **Replace counts with real series.** US 1850-1950: IPUMS USA (OCC1950). UK 1851-1911: I-CeM. US 1999+: BLS OEWS. For before 1841, use only named scholarly estimates (e.g., Allen's 240k handloom weavers), labelled "estimate".
3. **Change `censusSource` to `{source, table/page, method: census|estimate|projection}`**. Era IV future rows must say "projection".
4. **Drop the invented ordinal scores** (`dexterityLevel`, `cognitiveLoad`, `physicalLoad`, `capitalIntensity`, `diffusionSpeedYears`), or replace them with O*NET ability/activity importance scores through modern-SOC crosswalks, Autor-Dorn RTI, DOT 1977 strength ratings, and Comin-Hobijn CHAT diffusion lags.
5. **Fix the 11 prose errors** in section 3, and require a page citation for every `scholarNote`.
6. **Add an era-dating note** that says the boundaries are conventional, and cite Schwab (2016), Mokyr (1990/2009), Allen (2009), and Gordon (2016).
