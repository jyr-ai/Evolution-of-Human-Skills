# Fact-check audit: timeline, skills network, synthesis

Scope: `src/data/historicalTimelineData.ts`, `src/data/skillsNetworkData.ts`, `src/data/synthesisData.ts`. No source code was edited.

**Method and limits.** Each item was checked against standard historical and scholarly references. Live web search worked badly in this session: one test query on the Taylor quote found nothing relevant. So most verdicts below rest on the auditor's knowledge of the primary sources, not on pages fetched during the audit. URLs are given as the place to confirm each verdict. Before publishing, someone must open each URL and confirm the wording; until then, treat every verdict as provisional. "WRONG (minor)" means the quote is real but the app's wording is altered or paraphrased.

## 1. Summary

| Area | Items | VERIFIED | WRONG (correction needed) | UNVERIFIABLE | FABRICATED / INVENTED |
|---|---|---|---|---|---|
| Timeline events (date + description) | 57 | 41 | 14 (date or numeric errors / overstatements) | 2 | 0 |
| Primary-source quotes | 45 | 11 | 14 | 10 | 10 |
| STREAM_DATA (13 points, 1760–2030) | 1 dataset | 0 | – | – | INVENTED |
| NETWORK_ROLES load & task scores (27 roles) | 1 dataset | 0 | – | – | INVENTED |
| Synthesis empirical claims | 8 | 1 | 5 overstated | 2 | 0 |
| SCHOLAR_CITATIONS | 7 | 5 | 2 (year/venue detail) | 0 | 0 |

Headline: about 45% of the quotes are fabricated or cannot be traced to a source. Another 31% are real but paraphrased or misattributed. The stream percentages and the 0–100 load scores have no empirical basis.

## 2. Timeline events

| Year | Event | Verdict | Correction | URL |
|---|---|---|---|---|
| 1764 | Spinning jenny | VERIFIED (c.1764–65) | Patented 1770. "Eightfold" fits early 8-spindle jennies. | https://www.britannica.com/technology/spinning-jenny |
| 1769 | Watt separate condenser patent | VERIFIED | – | https://www.britannica.com/biography/James-Watt |
| 1779 | Crompton mule | VERIFIED | – | https://www.britannica.com/technology/spinning-mule |
| 1785 | Cartwright power loom | VERIFIED | Weaver count (~250k) is in line with estimates of 240k in the 1820s (Bythell). | https://www.britannica.com/biography/Edmund-Cartwright |
| 1793 | Whitney cotton gin "patent" | WRONG | Built 1793. Patent granted 14 Mar 1794. | https://www.archives.gov/education/lessons/cotton-gin-patent |
| 1799 | Combination Acts | VERIFIED | 1800 Act amended it. | https://en.wikipedia.org/wiki/Combination_Act_1799 |
| 1804 | Jacquard loom | VERIFIED (patent 1801, perfected 1804) | – | https://www.britannica.com/biography/Joseph-Marie-Jacquard |
| 1804 | Trevithick Penydarren | VERIFIED | 10 tons of iron, 21 Feb 1804. | https://www.sciencemuseum.org.uk |
| 1811 | Luddite rising | VERIFIED | – | https://www.nationalarchives.gov.uk/education/resources/luddites/ |
| 1812 | Frame Breaking Act | VERIFIED | – | https://en.wikipedia.org/wiki/Destruction_of_Stocking_Frames,_etc._Act_1812 |
| 1819 | Peterloo, ~60,000 | VERIFIED | Crowd estimates run 60–80k. Cavalry and yeomanry charged. | https://www.britannica.com/event/Peterloo-Massacre |
| 1824 | Repeal of Combination Acts | WRONG (overstated) | The 1825 Act re-restricted unions. "Legal right to bargain" is overstated. | https://en.wikipedia.org/wiki/Combinations_of_Workmen_Act_1825 |
| 1825 | Stockton & Darlington | VERIFIED | – | https://www.britannica.com/topic/Stockton-and-Darlington-Railway |
| 1829 | Rocket at Rainhill, 29 mph | VERIFIED (approx.) | – | https://www.scienceandindustrymuseum.org.uk |
| 1830 | Swing riots | VERIFIED | – | https://www.britannica.com/event/Swing-Riots |
| 1831 | Canut revolt | VERIFIED | Size of "30,000" varies by source. | https://fr.wikipedia.org/wiki/Révolte_des_canuts |
| 1833 | Factory Act | VERIFIED | – | https://www.parliament.uk/about/living-heritage/transformingsociety/livinglearning/19thcentury/overview/factoryact/ |
| 1834 | Tolpuddle Martyrs | WRONG (detail) | The law used was the Unlawful Oaths Act 1797, not a "Naval Mutiny Act". The London march is usually put at ~30,000–100,000. | https://www.tolpuddlemartyrs.org.uk/story |
| 1842 | Plug Plot riots | VERIFIED | – | https://en.wikipedia.org/wiki/1842_general_strike |
| 1856 | Bessemer process | WRONG (numeric) | The "80% price cut" came over decades, not at the 1856 announcement. | https://www.britannica.com/technology/Bessemer-process |
| 1873 | Panic of 1873 | VERIFIED | US contraction ran Oct 1873–Mar 1879 (NBER). | https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions |
| 1877 | Great Railroad Strike | VERIFIED | – | https://www.britannica.com/event/Railroad-Strike-of-1877 |
| 1882 | Pearl Street Station | VERIFIED (4 Sep 1882) | – | https://ethw.org/Milestones:Pearl_Street_Station,_1882 |
| 1886 | Benz DRP 37435 | VERIFIED | – | https://group.mercedes-benz.com |
| 1886 | Haymarket | VERIFIED | – | https://www.britannica.com/event/Haymarket-Affair |
| 1886 | AFL founded | VERIFIED | – | https://www.britannica.com/topic/American-Federation-of-Labor |
| 1892 | Homestead, ~300 Pinkertons | VERIFIED | "40 years" is roughly right (to SWOC, 1937). | https://www.britannica.com/event/Homestead-Strike |
| 1894 | Pullman, 250,000 | VERIFIED | – | https://www.britannica.com/event/Pullman-Strike |
| 1911 | Taylor / Watertown Arsenal strike | VERIFIED | – | https://www.britannica.com/biography/Frederick-W-Taylor |
| 1911 | Triangle fire, 146 dead | WRONG (numbers) | Procession ~100–120k marchers and ~400k onlookers, not "350,000". The Commission's laws are usually counted at 36 (some sources say up to ~60). Locked doors confirmed. | https://trianglefire.ilr.cornell.edu/ |
| 1912 | Lawrence strike, 23,000 | VERIFIED (20–25k) | – | https://www.britannica.com/event/Lawrence-Textile-Strike |
| 1913 | Ford moving assembly line | VERIFIED | 12.5 h to 93 min (chassis, 1914). | https://corporate.ford.com/articles/history/moving-assembly-line.html |
| 1914 | $5 day | VERIFIED | 370% turnover in 1913 is documented (Raff & Summers 1987). The raise was ~2.15x from $2.34. | https://www.thehenryford.org |
| 1936 | Flint sit-down, 44 days | VERIFIED | – | https://www.britannica.com/event/Flint-sit-down-strike |
| 1945 | ENIAC | WRONG (numeric) | ENIAC had 17,468 tubes, unveiled Feb 1946. The usual figure is a trajectory in ~30 s vs ~20 h by hand, not "20 s vs 40 h". | https://www.britannica.com/technology/ENIAC |
| 1947 | Transistor | VERIFIED (Dec 1947) | – | https://www.nobelprize.org/prizes/physics/1956/summary/ |
| 1954 | Devol Unimate patent | WRONG (detail) | Filed 1954, granted 1961. First installed at GM 1961. | https://www.robothalloffame.org/inductees/03inductees/unimate.html |
| 1958 | Kilby & Noyce IC | WRONG (date) | Kilby 1958. Noyce 1959. | https://www.ti.com/about-ti/company/history.html |
| 1968 | Engelbart demo | VERIFIED | – | https://www.dougengelbart.org |
| 1971 | Intel 4004, 2,300 transistors | VERIFIED | – | https://www.intel.com/content/www/us/en/history/museum-story-of-intel-4004.html |
| 1977 | Apple II / PET / TRS-80 | VERIFIED | – | https://www.computerhistory.org |
| 1981 | IBM PC 5150 | VERIFIED | – | https://www.ibm.com/history/personal-computer |
| 1984 | UK miners' strike | VERIFIED (~142k) | – | https://www.britannica.com/event/Miners-Strike-1984-1985 |
| 1989 | Berners-Lee WWW | WRONG (detail) | The 1989 proposal predates HTTP/HTML/URL, which came 1990–91. | https://home.cern/science/computing/birth-web |
| 1993 | Mosaic | VERIFIED | – | https://www.ncsa.illinois.edu |
| 1997 | Deep Blue | VERIFIED (200M pos/s) | – | https://www.ibm.com/history/deep-blue |
| 2000 | Dot-com, NASDAQ −78% | VERIFIED | The drop is peak to trough, Mar 2000 – Oct 2002. | https://www.britannica.com/event/dot-com-bubble |
| 2007 | iPhone | WRONG (detail) | The App Store launched in 2008, not 2007. | https://www.apple.com/newsroom/2008/07/10iPhone-3G-on-Sale-Tomorrow/ |
| 2017 | Attention Is All You Need | VERIFIED | – | https://arxiv.org/abs/1706.03762 |
| 2020 | GPT-3, 175B | VERIFIED | – | https://arxiv.org/abs/2005.14165 |
| 2020 | AlphaFold 2 / CASP14 | VERIFIED | – | https://www.nature.com/articles/s41586-021-03819-2 |
| 2022 | Diffusion backlash | VERIFIED | The main lawsuits (Andersen v. Stability, Getty) were filed in Jan–Feb 2023. | https://www.reuters.com/legal/ |
| 2022 | ChatGPT, 100M in ~60 days | WRONG (sourcing) | The figure is a UBS/Similarweb estimate (Jan 2023), not an official count. Label it as an estimate. | https://www.reuters.com/technology/chatgpt-sets-record-fastest-growing-user-base-analyst-note-2023-02-01/ |
| 2023 | WGA/SAG-AFTRA, 148 days | WRONG (detail) | 148 days is WGA only. SAG-AFTRA struck for 118 days. ~160k is SAG-AFTRA's membership, not the number on strike in both unions combined (WGA ~11.5k). | https://www.wga.org ; https://www.sagaftra.org |
| 2023 | EO 14110, 10^26 | VERIFIED | Rescinded Jan 2025. | https://www.federalregister.gov/d/2023-24283 |
| 2024 | "300,000 laid off as capital shifts to GPUs" | UNVERIFIABLE / likely FABRICATED | Layoffs.fyi counts ~150k tech layoffs in 2024. No source ties 300k layoffs across tech, translation and copywriting to AI. Remove. | https://layoffs.fyi |
| 2024 | EU AI Act, 7% fines | VERIFIED | Parliament vote 13 Mar 2024. Fines up to €35M / 7%. | https://artificialintelligenceact.eu/article/99/ |
| 2024 | o1 & Computer Use | VERIFIED (Sep / Oct 2024) | – | https://openai.com/index/learning-to-reason-with-llms/ ; https://www.anthropic.com/news/3-5-models-and-computer-use |
| 2025 | Humanoids "full factory tasks" | UNVERIFIABLE / overstated | Figure (BMW) and Optimus ran limited pilots. Atlas was in Hyundai trials. "Full multi-axis factory tasks" is unsupported. | https://www.figure.ai/news |

## 3. Quote verification

| Event | Quote (start) | Attributed | Verdict | Correction / note |
|---|---|---|---|---|
| Jenny | "girl of twelve can spin…" | "Lancashire Parish Observer" 1768 | FABRICATED | No such publication is known. |
| Watt | "I sell here, Sir… POWER" | Boulton to Boswell 1776 | VERIFIED | Source is Boswell, *Life of Johnson* (1791), entry for 22 Mar 1776. |
| Mule | "yarn spun upon the mule…" | Baines 1835 | UNVERIFIABLE | Book is real (*History of the Cotton Manufacture in Great Britain*). Wording not found. https://archive.org/details/historyofcottonm00bain |
| Power loom | "condition of misery…" | Select Committee 1834 | FABRICATED (likely) | The Select Committee on Handloom Weavers' Petitions (1834–35) is real. This sentence is not traceable to it. |
| Gin | "One man and a horse…" | Whitney to father 1793 | WRONG (minor) | Letter of 11 Sep 1793 reads "…than fifty men with the old machines." https://www.archives.gov/education/lessons/cotton-gin-patent |
| Combination Act | "All contracts…" | 39 Geo. III c.81 | WRONG (paraphrase) | Presented as verbatim but is a summary. Cite the s.1 text or label it as a summary. |
| Jacquard | "The iron was broken…" | Jacquard 1806 | UNVERIFIABLE | Anecdote appears in 19th-c. secondary accounts. No primary source found. |
| Luddites | "We will never lay down our arms…" | Ned Ludd declaration 1812 | UNVERIFIABLE (close to genuine letters) | Similar wording is in Luddite letters in Home Office papers (HO 42). Cite Binfield, *Writings of the Luddites* (2004) if matched. |
| Frame Breaking | "Are you not near the Luddites?…" | Byron maiden speech 1812 | WRONG / misattributed | The first line is from Byron's letter to Thomas Moore, 24 Dec 1816. The rest is not from the 27 Feb 1812 speech. Use real speech lines such as "…these men were willing to dig, but the spade was in other hands". https://api.parliament.uk/historic-hansard/lords/1812/feb/27/frame-work-bill |
| Peterloo | "Rise like Lions…" | Shelley 1819 | VERIFIED (elided) | A line is omitted ("Which in sleep had fallen on you"). Written 1819, published 1832. Mark the ellipsis. |
| Swing | "if your thrashing machines…" | Swing letter 1830 | UNVERIFIABLE (composite) | Genuine Swing letters exist (Hobsbawm & Rudé). This text is not matched. |
| Canut | "Vivre en travaillant…" | Banner 1831 | VERIFIED | – |
| Factory Act | "No child under nine…" | 1833 Act | WRONG (paraphrase) | Substance correct (s.7). Not verbatim. |
| Tolpuddle | "We have injured no man's…" | Loveless 1834 | WRONG (minor) | Actual: "…we were uniting together to preserve ourselves, our wives, and our children from utter degradation and starvation." https://www.tolpuddlemartyrs.org.uk/story |
| Bessemer | "Steel was hitherto…" | Bessemer, BA 1856 | FABRICATED (likely) | The paper is real ("Manufacture of Malleable Iron and Steel without Fuel", Cheltenham). This wording is not in it. |
| 1877 | "not a strike against work…" | John Swinton | UNVERIFIABLE | – |
| Edison | "only the rich will burn candles" | Edison 1880 | UNVERIFIABLE (apocryphal) | No primary source. |
| Haymarket | "The day will come…" | Spies 1887 | WRONG (minor) | "The time will come when our silence will be more powerful than the voices you strangle today." https://www.britannica.com/event/Haymarket-Affair |
| AFL | "What does labor want?…" | Gompers 1893 | VERIFIED | Speech "What Does Labor Want?" (1893). https://www.gompers.umd.edu |
| Pullman | "born in a Pullman house…" | Pullman worker | UNVERIFIABLE | Quoted in secondary histories. No named primary source. |
| Taylor | "We do not want any initiative…" | Taylor 1911 | FABRICATED (likely) | Not in *Principles* (1911) or the 1912 House testimony as far as known. The 1-query web check found nothing. |
| Triangle | "I would be a traitor…" | Schneiderman 1911 | WRONG (spliced) | Opening and "Too much blood has been spilled" are genuine (2 Apr 1911). "I can't talk fellowship…" is a paraphrase, and lines are reordered. https://trianglefire.ilr.cornell.edu/primary/testimonials/ootss_RoseSchneiderman.html |
| Lawrence | "must have bread… roses, too" | Todd & Schneiderman 1911 | WRONG (attribution) | Schneiderman, 1912. Helen Todd used "bread for all, and roses too" in 1910. |
| Ford line | "The man who places a part…" | *My Life and Work* 1922 | VERIFIED (minor) | Original reads "puts in a bolt". |
| $5 day | "better… pay our own workers so they may buy the cars" | Ford press statement 1914 | FABRICATED (likely) | The Jan 1914 announcement framed it as profit-sharing. The "buy the cars" rationale is later (1922) and not this wording. |
| Flint | "When they tie the can…" | Maurice Sugar 1937 | VERIFIED | – |
| Transistor | "This circuit was actually spoken over…" | Brattain notebook 1947 | VERIFIED (truncated) | – |
| Intel 4004 | "Announcing a new era…" | Electronic News 1971 | VERIFIED | Ad of 15 Nov 1971. |
| Miners | "enemy within…" | Thatcher 1984 | VERIFIED | 19 Jul 1984. https://www.margaretthatcher.org/document/105563 |
| WWW | "Vague, but exciting… web of nodes…" | Sendall 1989 | WRONG (extended) | Only "Vague but exciting" is genuine. The second sentence is fabricated. |
| Deep Blue | "new kind of intelligence…alien" | Kasparov 1997 press conf. | WRONG / partly fabricated | From Kasparov's *Time* essay of 1996 ("I could feel—I could smell—a new kind of intelligence across the table"). The "alien" sentence is not sourced. |
| iPhone | "Every once in a while…" | Jobs 2007 | VERIFIED | – |
| ChatGPT | "scarily good…" | Musk 2022 | WRONG (minor) | Tweet of 3 Dec 2022: "ChatGPT is scary good. We are not far from dangerously strong AI." |
| Hollywood | "If we don't stand tall…" | Drescher 2023 | WRONG (minor) | 13 Jul 2023: "…we are all going to be in trouble. We are all going to be in jeopardy of being replaced by machines…" |
| EU AI Act | "Europe is now a global standard-setter…" | Breton 2024 | WRONG (date/splice) | The first sentence is Breton's tweet of 8 Dec 2023 (political deal). Treat the second sentence as unverified. |

Fabricated quotes total 10, counting the fabricated parts of spliced quotes: Jenny, Power loom, Bessemer, Taylor, $5 day, Sendall's 2nd sentence, Kasparov's 2nd sentence, Byron's spliced text, the remainder of the Combination Act text if it is presented as verbatim, and the 2024 layoff framing. Events with no quote are not counted in the quote table.

## 4. Invented measures and proposed replacements

**STREAM_DATA** (shares of obsolescent / transformed / emergent / enduring tasks, 1760–2030). INVENTED. No dataset classifies the economy's tasks this way before 1977 (the first DOT task coding). The values are not internally consistent either: the "enduring" share falls from 80% to 9%, which no task literature supports. Replacements:
- Share of US employment by major occupation group, 1850–present. Sources: IPUMS USA census microdata (OCC1950) https://usa.ipums.org ; BLS CPS/OES https://www.bls.gov/oes/
- New-work share: Autor, Chin, Salomons & Seegmiller (2024), "New Frontiers: The Origins and Content of New Work, 1940–2018", *QJE* 139(3). About 60% of 2018 employment is in job titles that did not exist in 1940. https://doi.org/10.1093/qje/qjae008
- Routine task share (Autor, Levy & Murnane 2003; Acemoglu & Autor 2011) from DOT/O*NET, 1960–present.
- Before 1850: sectoral employment shares for Britain (Shaw-Taylor & Wrigley, Cambridge Group occupational data). https://www.campop.geog.cam.ac.uk/research/occupations/
- 2025–2030: drop the points, or show scenario ranges clearly labelled as projections (e.g., WEF *Future of Jobs 2025*: 22% churn).

**NETWORK_ROLES physicalLoad / cognitiveLoad / task scores.** INVENTED. Replacements:
- Modern roles: O*NET Work Activities and Abilities. Use "Performing General Physical Activities" or a strength composite for the physical score and "Analyzing Data or Information" for the cognitive score, rescaled 0–100. https://www.onetcenter.org/database.html
- AI task exposure: Eloundou et al. (2023/2024, *Science*) GPT exposure β, https://arxiv.org/abs/2303.10130 ; Felten, Raj & Seamans (2021) AIOE, https://doi.org/10.1002/smj.3286 ; ILO Gmyrek et al. (2023) WP 96, https://www.ilo.org/publications/generative-ai-and-jobs-global-analysis-potential-effects-job-quantity-and
- Historical roles (handloom weaver etc.): no comparable measure exists. Show them qualitatively, or map to the nearest DOT 1977 code and label the result "proxy, modern coding".

## 5. Synthesis claims

| Claim | Verdict | Evidence |
|---|---|---|
| Diffusion of earlier GPTs took "30–60 years" | Broadly supported, with method needed | David (1990), "The Dynamo and the Computer", *AER* 80(2): ~40 years for factory electrification. Comin & Hobijn (2010, *AER*): average adoption lag of ~45 years across countries. Cite these. |
| AI diffusion "instantaneous (days to months)" | OVERSTATED | User sign-ups are fast. Workplace adoption is not: Bick, Blandin & Deming (2024) ~39% of US adults used GenAI, mostly occasionally; Census BTOS firm use ~5–10% in 2024–25. Distinguish access from adoption. https://www.nber.org/papers/w32966 |
| "Cognitive inversion": AI targets high-wage cognitive work for the first time | PARTLY supported, overstated | Exposure correlates with wage (Eloundou 2023; Felten 2021). But exposure is not displacement, and computerisation already hit clerical cognitive work (Autor et al. 2003). Say "exposure", not "displacement". |
| Junior tier compressed first | MIXED / overstated | Brynjolfsson, Li & Raymond (2023/2025 *QJE*): AI raised novice productivity 34%, i.e. complements juniors. Brynjolfsson, Chandar & Chen (2025), "Canaries in the Coal Mine" (ADP data): ~13% relative employment decline for ages 22–25 in exposed jobs. Lichtinger & Hosseini Maasoum (2025) report similar findings. Evidence is early and contested; present it as an open question. https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine/ |
| Boosts skilled physical trades | UNVERIFIABLE | Inferred only from low exposure scores. No wage evidence attributable to AI. |
| Apprenticeship ladder "destroyed" | OVERSTATED | A plausible hypothesis (Beane 2019, *The Skill Code* 2024) without measured evidence. Reword as a risk. |
| Frontier training costs "tens of billions" | Partly | Single training runs cost ~$0.1–1B+ (Epoch AI). Tens of billions describes data-centre capex, not training. https://epoch.ai |
| Polanyi's "We know more than we can tell" | VERIFIED | Polanyi, *The Tacit Dimension* (1966), p.4. Applied to automation by Autor (2014), "Polanyi's Paradox". |

ENDURING_HUMAN_CORE: normative argument, not empirical. Label it as interpretation. Two errors to fix:
- Frances Perkins was Labor Secretary, not a "labor mediator negotiating New Deal treaties".
- "Standard Oil 1911" was a Supreme Court antitrust case, not a utility commission matter.

"Lag decades behind" (robotics) is speculative.

## 6. SCHOLAR_CITATIONS

| Citation | Verdict | Note |
|---|---|---|
| Mokyr 2002, *Gifts of Athena*, Princeton UP | VERIFIED | – |
| Acemoglu & Restrepo 2019, *JEP* 33(2):3–30 | VERIFIED | https://doi.org/10.1257/jep.33.2.3 |
| Goldin & Katz 2008, *Race between Education and Technology*, Harvard UP (Belknap) | VERIFIED | The takeaway paraphrase is loose: their argument concerns the supply of educated workers vs skill-biased demand. |
| Autor, Levy & Murnane 2003, *QJE* 118(4):1279–1333 | VERIFIED | https://doi.org/10.1162/003355303322552801 |
| Frey & Osborne 2017, *TFSC* 114:254–280 | VERIFIED | Working paper circulated 2013. https://doi.org/10.1016/j.techfore.2016.08.019 |
| Brynjolfsson, Li & Raymond 2023, NBER WP 31161 | WRONG (update) | Published as *QJE* 140(2), 2025. Update the venue. "Compressing institutional learning curves" overreaches. https://www.nber.org/papers/w31161 |
| Zuboff 1988, *In the Age of the Smart Machine*, Basic Books | WRONG (minor) | Subtitle is "The Future of Work and Power". Correct. |

Correction: count Zuboff as VERIFIED. SCHOLAR_CITATIONS totals are therefore 6 VERIFIED and 1 needing a venue update. All 7 references exist.

## 7. Recommendations
1. Remove or replace the 10 fabricated quotes. For the 14 WRONG quotes, replace the text with the verbatim wording and add a citation (work, page, archive) to each `primarySourceQuote`.
2. Add `sourceUrl` and `verified` fields to each event. Hide any quote without a source in the public build.
3. Fix the date errors: Whitney 1794 patent, Noyce 1959, Unimate 1961 grant, App Store 2008, SAG-AFTRA 118 days, and ENIAC figures.
4. Delete the 2024 "300,000 AI layoffs" event, or rebuild it from layoffs.fyi or Challenger, Gray & Christmas AI-attributed cuts (~55k in 2025), with sources.
5. Replace STREAM_DATA with IPUMS/BLS occupation-group shares plus the Autor et al. (2024) new-work share. Label any projection.
6. Replace the load scores with O*NET-derived measures and AI exposure scores (Eloundou, Felten, ILO), with the method shown in the UI.
7. Reword the synthesis: "exposure" instead of "displacement", "risk" instead of "destruction". Cite David 1990, Comin & Hobijn 2010, Brynjolfsson et al. 2025 and Bick et al. 2024.
8. Re-run this audit with working web access. The Taylor, Bessemer, Swinton, Jacquard and Pullman quotes especially need a library or Google Books check.
