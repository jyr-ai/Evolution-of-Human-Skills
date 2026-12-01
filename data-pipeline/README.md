# Data pipeline

Rebuilds the study's data from primary sources. Every published number must be
reproducible from a script here. See `../research/audit/` for why.

```bash
./fetch_sources.sh                       # downloads open sources into raw/
python3 build_occupations_today.py       # writes output/occupations_today.csv
```

## Outputs

### `output/occupations_today.csv` (879 occupations)
| Column | Meaning | Source |
|---|---|---|
| `onet_soc`, `title` | O*NET-SOC 2019 occupation | O*NET 29.1 |
| `cognitive_demand` | Mean importance (1–5) of the 21 O*NET cognitive abilities (`1.A.1.*`) | O*NET 29.1 Abilities |
| `physical_demand` | Mean importance (1–5) of the 19 psychomotor + physical abilities (`1.A.2.*`, `1.A.3.*`) | O*NET 29.1 Abilities |
| `job_zone` | Preparation needed, 1 (little) to 5 (extensive) | O*NET 29.1 Job Zones |
| `ai_exposure_beta` | Share of tasks an LLM could speed up ≥50% (β = E1 + ½E2), GPT-4 rated | Eloundou et al. 2024 |
| `ai_exposure_human` | Same, human-rated | Eloundou et al. 2024 |

`cognitive_demand` and `physical_demand` are simple averages we define here.
They are a documented summary of O*NET ratings, not an external index.

First results: exposure rises with preparation (mean β by Job Zone 1→4:
0.06, 0.19, 0.33, 0.51; Zone 5: 0.45) and correlates −0.80 with physical demand.

## Sources still needed
| Source | Use | Status |
|---|---|---|
| IPUMS USA (1850–2020 census samples) | Occupation counts over 170 years | Needs a free IPUMS account + API key |
| BLS OEWS 2024 | Employment and wages today | bls.gov blocks automated download; fetch manually |
| Autor & Dorn (2013) occ1990dd crosswalk + task measures | Link historical and modern occupations; routine task intensity | To add |
| Maddison Project Database 2023 | GDP per capita context | Host blocks automated download; fetch manually |
| Autor, Chin, Salomons & Seegmiller (2024) | Share of jobs in new work titles | To add |

## Licenses
O*NET: CC BY 4.0 (credit "O*NET 29.1 Database, U.S. Department of Labor").
Eloundou et al. data: published by the authors on GitHub (openai/GPTs-are-GPTs).
