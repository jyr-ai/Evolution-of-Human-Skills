# Audit: `src/data/wealthOfNationsData.ts`

Audited 2026-11-30. Scope: 4 eras, 34 country entries (9 + 8 + 8 + 9). Read-only audit; no source code was changed.

**Sources used (downloaded and parsed, not taken from memory):**
- Maddison Project Database 2023 (MPD2023, 2011 int.$): https://dataverse.nl/api/access/datafile/421302 (Bolt & van Zanden 2024, doi:10.34894/INZBF2)
- Maddison Project 2013 update (1990 Geary-Khamis $, which matches the 2010 Maddison "Historical Statistics"): https://www.rug.nl/ggdc/historicaldevelopment/maddison/data/mpd_2013-01.xlsx
- World Bank WDI, GDP current US$ (NY.GDP.MKTP.CD) and GDP per capita current US$ (NY.GDP.PCAP.CD), https://data.worldbank.org. Values in the table marked "WB" are approximate and come from memory of WDI. Re-pull them before publishing.

## 1. Summary table

| Field / claim type | Verdict | Count (values) | Replacement |
|---|---|---|---|
| startGdpPerCapita / endGdpPerCapita, eras 1–2 (1760–1930) | Mostly VERIFIED against Maddison 2010/2013 (1990 GK$), but **mislabelled** as "Maddison 2020", which uses 2011$. The 1760 values are WRONG or UNVERIFIABLE. | 34 (about 20 verified, about 6 wrong, about 8 unverifiable) | Use MPD2023 (2011$) everywhere and label the unit, or keep 1990 GK$ and cite Maddison 2010 |
| GDP per capita, era 3 (1969–2016) | WRONG: units are mixed. Start values are roughly 1990 GK$ for some countries (US, DE, JP, UK) and nominal US$ for others (CN, KR, IN). End values look nominal, except US 2016 at 53,015, which is close to MPD 2011$. | 16 | MPD2023 (one unit), or WDI constant 2015 US$ |
| GDP per capita, era 4 (2017–2026) | Nominal current US$. The 2017 values are roughly right (UNVERIFIABLE in detail). The 2026 values are projections presented as fact. | 18 | WDI / IMF WEO nominal values, with 2025–26 labelled "IMF WEO projection (Oct 2025)" |
| startTotalGdpBillions / endTotalGdpBillions | Eras 1–2: 1990 GK$ billions, partly verified (US 1870 98.4 and UK 1870 100.2 match Maddison 1990 GK$). Era 3 start: nominal (US 1969 1,019.9 = WDI nominal exactly). Eras 3–4: nominal. Unit is never stated, and the series cannot be compared across eras. | 68 | Population × GDP pc from MPD2023 (gdppc × pop), in one unit |
| startSkillDiversity / endSkillDiversity (0–100) | INVENTED. No dataset or method is defined, and none of the cited sources produce it. | 68 | Harvard Atlas Economic Complexity Index (1995+), Barro-Lee / Lee-Lee (1870+) years of schooling, or A'Hearn et al. numeracy (ABCC). Otherwise drop. |
| startTechMight / endTechMight (0–100) | INVENTED. | 68 | Comin & Hobijn CHAT / Comin-Hobijn-Rovito technology adoption (1800–2000), Bairoch per-capita industrialization levels (1750–1980), UNIDO MVA per capita (1990+), IFR robot density (recent). Otherwise drop. |
| riskSummary.manualReplacementRisk / cognitiveReplacementRisk / compositeAutomationExposure | INVENTED. No defined method; retroactive "automation risk" for 1760 does not exist in any dataset. | 102 | Era 4 only: Frey & Osborne (2017), Arntz-Gregory-Zierahn OECD (2016), Nedelkoska & Quintini OECD (2018), Eloundou et al. (2023) occupation exposure, IMF Cazzaniga et al. (2024) "AI exposure" by country. Drop for eras 1–3 or replace with narrative. |
| mostVulnerableSector / safestOrAscendantSector | UNVERIFIABLE (qualitative judgement) | 68 | Keep as labelled editorial text |
| academicSource | Mostly real works, but **none contains the index values**. Sources are cited for numbers they do not provide. | 34 | Per-field citations (see §3) |
| historicalContext / eraKeyInsights | Mixed: several factual errors (§4) and internal inconsistencies | 34 + 12 | Fix as listed |

Verdict totals by value count (approximate): VERIFIED about 25; WRONG about 35 (all era-3 GDP pc, the 1760 values, India 1930, Germany 1930, plus text errors); UNVERIFIABLE about 90 (era-4 GDP and totals, sector labels, era 1–2 totals not checked); INVENTED 306 (skill diversity, tech might and risk indices across all 34 entries).

## 2. Checked values

Unit columns: "M2013" = Maddison 2013 update, 1990 GK$. "MPD23" = Maddison 2023, 2011$.

| Country | Year | App value | M2013 (1990 GK$) | MPD23 (2011$) | Other | Verdict |
|---|---|---|---|---|---|---|
| Great Britain | 1850 | 2,330 | 2,330 (Maddison 2010) | 4,332 | — | VERIFIED (1990 GK$), mislabelled source |
| Great Britain | 1760 | 1,695 | no 1760 obs. (1700: 1,250; 1820: 1,706) | 2,915 | — | UNVERIFIABLE; looks like an 1820 value placed at 1760 |
| Great Britain | 1870 | 3,190 | 3,190 | 5,829 | — | VERIFIED (GK$) |
| Belgium | 1850 | 1,841 | 1,847 | 2,944 | — | VERIFIED (about 0.3% off) |
| France | 1850 | 1,597 | 1,597 | 2,545 | — | VERIFIED (GK$) |
| France | 1870 | 1,876 | 1,876 | 2,990 | — | VERIFIED |
| France | 1930 | 4,532 | 4,532 | 7,224 | — | VERIFIED |
| United States | 1850 | 1,806 | 1,849 | 3,632 | — | WRONG (slightly; 1,849) |
| United States | 1870 | 2,445 | 2,445 | 4,803 | — | VERIFIED |
| United States | 1930 | 6,213 | 6,213 | 10,695 | — | VERIFIED |
| German States | 1850 | 1,428 | 1,428 | 2,276 | — | VERIFIED |
| Germany | 1870 | 1,839 | 1,839 | 2,931 | — | VERIFIED |
| Germany | 1930 | 4,039 | 3,973 | 6,333 | — | WRONG (3,973) |
| Qing China | 1760 | 980 | none (1700: 600; 1820: 600) | 1,022 | — | WRONG: mixes a 2011$-scale value with the 1990 GK$ value of 600 for 1850, which creates a fake 39% decline |
| Qing China | 1850 | 600 | 600 | 858 | — | VERIFIED (GK$) |
| China | 1870 | 530 | 530 | 945 | — | VERIFIED |
| China | 1930 | 562 | 568 | 1,012 | — | VERIFIED (about 1%) |
| India | 1760 | 850 | none (1700: 550; 1820: 533) | n/a | — | WRONG / UNVERIFIABLE; inconsistent with the GK$ series |
| India | 1870 | 533 | 533 | 850 | — | VERIFIED |
| India | 1930 | 617 | 726 | 1,157 | — | WRONG (726) |
| Japan | 1870 | 737 | 737 | 1,580 | — | VERIFIED |
| Japan | 1930 | 1,860 | 1,850 | 3,334 | — | VERIFIED (about 0.5%) |
| Japan | 1850 | 810 | 681 | 1,436 | — | WRONG (681) |
| Russia/USSR | 1870 | 940 | ~943 (Former USSR) | 1,596 | — | VERIFIED (approx.) |
| USA | 1969 | 15,000 | 15,179 | 24,195 | WB nominal ≈ 4,900 | WRONG unit mix (GK$ start vs nominal-ish end) |
| USA total | 1969 | 1,019.9 bn | — | 4,904 bn | WB nominal 1,019.9 bn | Matches nominal, but GDP pc in the same row is GK$: inconsistent |
| USA | 2016 | 53,015 | — | 53,301 | WB nominal ≈ 57,900 | WRONG / unit unclear; total 18,715 bn is nominal (WB ≈ 18,745 bn) |
| China | 1969 | 165 | 713 | 1,264 | WB nominal ≈ 90–100 | WRONG (matches no source) |
| China | 2016 | 8,120 | — | 14,139 | WB nominal ≈ 8,100 | Nominal; inconsistent with the 1969 basis |
| Japan | 1969 | 9,650 | 8,874 | 14,145 | WB nominal ≈ 1,670 | WRONG |
| Germany | 1969 | 12,100 | 10,440 | 16,641 | — | WRONG |
| South Korea | 1969 | 240 | — | 2,764 | WB nominal ≈ 240 | Nominal; mixed with GK$ values for other countries in the same year |
| India | 1969 | 190 | 845 | 1,347 | WB nominal ≈ 100 | WRONG |
| Brazil | 1969 | 2,100 | 2,860 | 4,313 | WB nominal ≈ 370 | WRONG |
| China | 2017 | 8,880 | — | 15,030 | WB nominal ≈ 8,820 | VERIFIED (nominal) but unlabelled |
| USA | 2017 | 59,900 | — | 54,152 | WB nominal ≈ 60,100 | VERIFIED (nominal) |
| Taiwan | 2017 | 25,080 | — | 44,618 | IMF nominal ≈ 25,000 | VERIFIED (nominal) |
| Any | 2026 | e.g. US 82,500 | — | — | IMF WEO projection | UNVERIFIABLE as fact; must be labelled a projection |

**Unit finding:** eras 1–2 use 1990 GK$ (Maddison 2001/2010) while citing "Maddison 2020" (2011$). Era 3 mixes 1990 GK$ and nominal US$, sometimes within one row. Era 4 uses nominal US$. The chart therefore compares numbers in different units across eras and countries, and the per-era "growth" readings are meaningless in era 3.

## 3. academicSource check

None of the 34 cited works gives skill diversity, tech might or automation risk scores. Examples:
- Allen (2009), *The British Industrial Revolution in Global Perspective*: wages and energy prices; no "tech might index".
- Broadberry & Gupta (2009) and Broadberry et al. (2018): real wages and GDP pc for India/China, giving values different from the app's 1760 figures.
- Gerschenkron (1962), Habakkuk (1962), Hounshell (1984), Chandler (1977), Hall & Soskice (2001), Amsden (1989): qualitative or historical works with no country scores of this kind.
- Goldin & Katz (2008): US education and wage data; usable for real schooling series, but not for these indices.
- Eloundou et al. (2023): occupation-level LLM exposure for the **US only**. It gives no country "cognitive replacement risk".
- Acemoglu & Restrepo (2020): US robot exposure by commuting zone, not a national index.
- "World Bank Miracle Report (1993)", "Rhodium Group (2024)", "BOK Economic Review (2024)", "NASSCOM AI Impact Assessment (2024)": either vague or not checkable as cited.

Verdict: academicSource gives citations that look authoritative for numbers the cited works do not contain. This is misleading and must be replaced with per-field citations.

## 4. Factual errors and issues in text

| Location | Claim | Finding |
|---|---|---|
| GB era 1 | "50% of the world's pig iron … by 1850" | Roughly right. UK produced about 2.25 Mt in 1850, and contemporaries put this at about half of world output. Cite a source (e.g. Mitchell, *British Historical Statistics*). |
| GB era 1 | "68% of commercial steam power by 1850" | UNVERIFIABLE and probably overstated. Mulhall/Landes-type estimates give the UK about 1.3M hp around 1850, roughly 30–40% of world steam power. Remove or source it. |
| Era 1 insight | "Britain rose from 28 to 92 index points" | Internal inconsistency: the data says 94. Also an invented index. |
| Era 1 insight | "Cognitive tasks remained 100% human-dominated" | Rhetorical; not a measured figure. |
| DE era 2 | "Germany dominated synthetic dyes (Haber-Bosch, 85% world share)" | ERROR: Haber-Bosch is ammonia synthesis (1909–13), not dyes. The dye share is roughly right (Germany about 80–90% of world dye output in 1913; Murmann 2003). |
| JP era 3 | ">50% of global industrial robot fabrication by the 1990s" | Plausible. Japan held a majority of world robot stock and production around 1990 (IFR). Needs an IFR citation. |
| CN era 4 | "60% of EVs, 75% of solar cells, 52% of new robot installations" | Robots: IFR 2023 gives 51% (276k of 541k), roughly correct. EVs: IEA Global EV Outlook 2024 puts China at about 60–70% of production, OK. Solar cells: understated; IEA puts China above 80–85% of cell manufacturing (https://www.iea.org/reports/solar-pv-global-supply-chains). |
| TW era 4 | "TSMC >90% of leading-edge chips" | Widely cited (BCG/SIA 2021 estimate of about 92% of sub-10nm capacity in Taiwan). Should be phrased as "Taiwan" and cited. |
| IN era 1 | "undercut Indian handloom prices by 80%" | UNVERIFIABLE; no source. |
| Era 3 insight | China "22→78 skill, 14→82 might" | Matches the file, but the index is invented. |
| Era 4 insight | "cognitive risk 78–88% vs manual 55–68%" | INVENTED ranges with no method. |
| Era 4 | 2026 GDP values | Projections presented as observed. |

## 5. Recommendations

1. **GDP pc:** replace every value with MPD2023 `gdppc` (2011$) for 1760–2022. Use a nearby benchmark year with a note where a year is missing (e.g. there is no Belgium, US, India or Japan value for 1760). Label the axis "GDP per capita, 2011 int.$ (Maddison Project 2023)". For 2023–26, splice using IMF WEO real growth rates and label it "projection".
2. **Total GDP:** compute `gdppc × pop` from MPD2023 in the same unit. Do not mix with WDI nominal.
3. **Skill diversity:** drop it, or replace with an era-appropriate real series: years of schooling (Lee & Lee 2016 long-run dataset, 1870–2010; Barro-Lee 1950+), ABCC numeracy (Clio-Infra), or the Atlas of Economic Complexity ECI (1995+). Label each.
4. **Tech might:** drop it, or replace with Bairoch (1982) per-capita industrialization levels (1750–1913, UK 1900 = 100), Comin & Hobijn CHAT (steam/rail/electricity/telephones per capita), UNIDO MVA pc (1990+), and IFR robot density (2010s+).
5. **Automation risk fields:** delete them for eras 1–3. For era 4, use IMF SDN/2024/001 (Cazzaniga et al.) country AI-exposure shares or OECD (Nedelkoska & Quintini 2018) "high risk of automation" shares, citing the exact figure. Never present a composite without a published method.
6. **academicSource:** replace the single string with per-field citations (dataset, version, URL, unit).
7. Fix the text errors in §4: Haber-Bosch, the 68% steam claim, solar share, 92 vs 94, and projection labels.
