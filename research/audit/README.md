# Data audit — Evolution of Human Skills

Audit of every dataset in `src/data/` against published sources, run before the
storytelling redesign. Detailed reports:

| Report | Scope |
|---|---|
| [wealth-of-nations.md](wealth-of-nations.md) | `wealthOfNationsData.ts` — 34 country entries, GDP, indices |
| [industrial-eras.md](industrial-eras.md) | `industrialErasData.ts` — 60 workforce stats, ratings, era dates |
| [timeline-network-synthesis.md](timeline-network-synthesis.md) | timeline events & quotes, `STREAM_DATA`, role scores, synthesis claims |
| [bibliography.md](bibliography.md) | 167 references in `bibliographyData.ts` |

## Headline results

| Dataset | Verified | Wrong | Unverifiable | Invented / fabricated |
|---|---|---|---|---|
| Nations: values (~450) | ~25 | ~35 | ~90 | **306** (all Skill Diversity, Tech Might, risk scores) |
| Workforce prevalence (60) | 4 | 8 | 18 | **30**; every `percentage` unsupported |
| Timeline events (57) | 41 | 14 | 2 | — |
| Primary-source quotes (45) | 11 | 14 (paraphrased/misattributed) | 10 | **10** |
| Streamgraph & role load scores | — | — | — | **all** |
| Synthesis claims (8) | 1 | 5 overstated | 2 | — |
| Bibliography (167) | 116 | 15 minor + 12 misattributed + 10 don't support | — | **14** |

## Keep
- The four-era framing (Eras I–II are standard; III–IV dates need justification).
- Most timeline events (after date fixes) and verified quotes.
- The strong real literature: Autor, Levy & Murnane 2003; Autor, Katz & Kearney 2006;
  Acemoglu & Restrepo 2019/2020; Autor et al. 2024 (new work); Frey & Osborne 2017;
  Eloundou et al. 2024; Brynjolfsson, Li & Raymond 2025; Goldin & Katz; Allen 2009;
  Mokyr; Crafts; Maddison Project; Bessen; Polanyi; Comin & Hobijn 2010; David 1990.

## Remove
- All composite indices and 0–100 / Low–High scores (no method exists).
- `STREAM_DATA` percentages.
- Workforce `percentage` fields and counts tied to fabricated association/union sources.
- Fabricated quotes and the 14 fabricated references.

## Rebuild from
| Need | Source |
|---|---|
| Occupations over time (US 1850+) | IPUMS USA census microdata |
| Occupations UK 1851–1911 | I-CeM |
| Occupations today | BLS OEWS / CPS |
| Physical vs cognitive demands | O*NET abilities & work activities |
| Routine task intensity | Autor & Dorn (2013) task measures |
| New work | Autor, Chin, Salomons & Seegmiller (2024) |
| AI exposure | Eloundou et al. (2024), Felten et al. (2021), ILO (2023), IMF (2024) |
| GDP per capita | Maddison Project Database 2023 (2011$), IMF for projections |
| Technology adoption | Comin & Hobijn CHAT |

## Caveats
- The timeline/quote audit ran with limited web access; quote verdicts are provisional
  and must be re-checked against the URLs listed before publication.
- World Bank comparison values in the nations report were from memory; re-pull them.
- Pre-1841 figures can only be scholars' estimates and must be labeled as such.
