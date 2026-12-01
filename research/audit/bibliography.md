# Bibliography audit: src/data/bibliographyData.ts

Audited 167 entries on 2026-11-30. Method: Crossref API lookups for journal articles, one web search, and title/publisher checks against standard references for the monographs. Monographs marked VERIFIED are well-known books whose bibliographic details match. Specific numbers attributed to them were spot-checked only where flagged, so a VERIFIED book does not certify every number the app attributes to it.

## Summary counts

- **VERIFIED**: 116
- **MINOR ERROR**: 15
- **MISATTRIBUTED**: 12
- **DOES NOT SUPPORT**: 10
- **FABRICATED**: 14

Main pattern: the academic books and papers are almost all real. The fabrication is concentrated in **institutional or archival 'reports'** invented to carry workforce headcounts (e.g. ~260,000 designers, ~190,000 machinists, ~160,000 welders). Treat every Skill Matrix headcount tied to an association, union or archive source as unsourced until it is replaced with BLS/Census data.

## Full table

| id | title | verdict | fix / note | DOI / URL |
|---|---|---|---|---|
| abbate-1999 | Inventing the Internet | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| acemoglu-restrepo-2019 | Automation and new tasks: how technology displaces and reinstates labor | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1257/jep.33.2.3 |
| acemoglu-restrepo-2020 | Robots and jobs: evidence from US labor markets | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1086/705716 |
| aiga-1998 | Design Census and Graphic Communications Workforce Survey | FABRICATED | No AIGA "Design Census" exists for 1998 (AIGA Design Census began 2016). The ~260,000 figure has no source. |  |
| aitken-1960 | Taylorism at Watertown Arsenal: Scientific Management in Action, 1908–1915 | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| allen-2003 | Farm to Factory: A Reinterpretation of the Soviet Industrial Revolution | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| allen-2009 | The British Industrial Revolution in Global Perspective | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| aba-2023-2024 | ABA Profile of the Legal Profession & Legal Technology Survey Report | MISATTRIBUTED | Both reports are real (ABA Profile of the Legal Profession; ABA Legal Technology Survey Report). The 180,000 / 450,000 headcounts were not found in them. |  |
| acr-2024 | Commission on Human Resources Workforce & Clinical AI Adoption Survey | MISATTRIBUTED | The ACR exists, but this survey title is garbled. The ACR Commission on Human Resources workforce survey is real, with a different scope. The ~35,000 figure is roughly plausible, but no source was found. |  |
| aia-2005 | The Business of Architecture: AIA Firm Survey Report | MINOR ERROR | The AIA Firm Survey is real; the edition year and title wording need checking (2006 edition titled "The Business of Architecture"). |  |
| ama-2024 | Marketing Workforce & Generative AI Content Operations Report | FABRICATED | No such AMA report found. The ~310,000 "prompt curators" figure has no source. |  |
| asta-2010 | Travel Agency Industry Census & Distribution Channels Report (1990–2010) | FABRICATED | No ASTA "Industry Census 1990–2010" found. The 60% / ~130,000 figures have no source; use BLS OES travel agents instead. |  |
| amodei-2016 | Concrete problems in AI safety | VERIFIED | Exists as cited; author, year, title and publisher match. | arXiv:1606.06565 |
| amsden-1989 | Asia's Next Giant: South Korea and Late Industrialization | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| att-archives-1920 | Bell System Traffic Engineering & Central Office Operator Personnel Ledgers | FABRICATED | The AT&T Archives exist, but this "Personnel Ledgers" document title is invented. The 3.8% figure has no source; use the US Census 1920 occupations count of telephone operators. |  |
| avia-2024 | State of the Autonomous Vehicle Industry & Teleoperation Safety Report | FABRICATED | No AVIA "Teleoperation Safety Report" found. The staffing ratios have no source. |  |
| autor-katz-kearney-2006 | The polarization of the U.S. labor market | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1257/000282806777212620 |
| autor-levy-murnane-2003 | The skill content of recent technological change: an empirical exploration | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1162/003355303322552801 |
| baines-1835 | History of the Cotton Manufacture in Great Britain | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| bakos-2001 | The emerging landscape for retail e-commerce | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1257/jep.15.1.69 |
| bok-2024 | Economic Outlook & Semiannual Industrial Competitiveness Review | MISATTRIBUTED | The BOK publishes an "Economic Outlook", but the "Semiannual Industrial Competitiveness Review" is invented. |  |
| bessen-2015 | Learning by Doing: The Real Connection between Innovation, Wages, and Wealth | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| bloom-1984 | The 2 sigma problem: the search for methods of group instruction as effective as one-to-one tutoring | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.3102/0013189X013006004 |
| fed-bulletin-1985 | Federal Reserve Bulletin: Electronic Funds Transfer and Retail Branch Banking Surveys | MISATTRIBUTED | The Federal Reserve Bulletin is real, but no specific article is identifiable. The 480,000 tellers figure matches BLS (~485k in 1985); cite BLS. |  |
| bolt-maddison-2020 | Maddison style estimates of the evolution of the world economy: a new 2020 update | VERIFIED | Exists as cited; author, year, title and publisher match. | https://www.rug.nl/ggdc/historicaldevelopment/maddison/ |
| braverman-1974 | Labor and Monopoly Capital: The Degradation of Work in the Twentieth Century | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| bresser-pereira-2010 | Globalization and Competition: Why Some Emergent Countries Succeed while Others Fall Behind | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| british-iron-1850 | Annual Statistical Returns of Pig Iron Furnaces, Puddling Mills, and Machine Tool Shops | FABRICATED | The British Iron Trade Association was founded in 1875, so an 1850 return from it is anachronistic. The ~18,000 puddlers figure has no source. |  |
| british-parliament-1834 | Parliamentary Returns, Select Committee on Hand-Loom Weavers (1834), Combination Act 1799 (39 Geo. III c. 81), & Factory Act 1833 (3 & 4 Will. IV c. 103) | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| broadberry-1998 | How did the United States and Germany overtake Britain? A sectoral analysis of comparative productivity levels, 1870–1990 | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1017/S0022050700020544 |
| broadberry-burhop-2007 | Comparative productivity in British and German manufacturing before World War II: reconciling direct benchmark estimates and time series projections | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1017/S002205070700013X |
| broadberry-guan-li-2018 | China, Europe, and the Great Divergence: a study in historical national accounting, 980–1850 | DOES NOT SUPPORT | The paper is real, but the figures are garbled. Chinese GDP per capita (1990$) falls from ~1,000+ (Northern Song) to ~600 by 1850; the paper does not give "$980 to $600 in 1760–1850". | https://doi.org/10.1017/S0022050718000529 |
| broadberry-gupta-2009 | Lancashire, India, and shifting competitive advantage in cotton textiles, 1700–1850: the neglected role of factor prices | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1111/j.1468-0289.2008.00438.x |
| brooks-1987 | No silver bullet: essence and accidents of software engineering | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1109/MC.1987.1663532 |
| brown-gpt3-2020 | Language models are few-shot learners | VERIFIED | Exists as cited; author, year, title and publisher match. | arXiv:2005.14165 |
| brynjolfsson-2022 | The Turing Trap: the promise & peril of human-like artificial intelligence | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1162/daed_a_01915 |
| brynjolfsson-li-raymond-2023 | Generative AI at Work | MINOR ERROR | The NBER WP reports 5,179 agents. Now published in QJE 140(2) (2025); doi:10.3386/w31161. | https://doi.org/10.3386/w31161 |
| brynjolfsson-mcafee-2014 | The Second Machine Age: Work, Progress, and Prosperity in a Time of Brilliant Technologies | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| carlyle-1829 | Signs of the Times | VERIFIED | Exists as cited; author, year, title and publisher match. | https://en.wikipedia.org/wiki/Signs_of_the_Times_(essay) |
| caron-1979 | An Economic History of Modern France | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| chandler-1977 | The Visible Hand: The Managerial Revolution in American Business | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| choi-2023 | ChatGPT goes to law school | MINOR ERROR | Published as 71 J. Legal Educ. 387 (2022); SSRN 4335905 (2023). | https://doi.org/10.2139/ssrn.4335905 |
| christensen-1997 | The Innovator's Dilemma: When New Technologies Cause Great Firms to Fail | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| c2pa-ieee-2024 | Content Credentials Technical Specification (Version 2.1) & IEEE Media Forensics Standards | MISATTRIBUTED | C2PA Spec 2.1 (2024) is real. The "IEEE Media Forensics Standards" part is vague or invented; drop it. |  |
| codd-1970 | A relational model of data for large shared data banks | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1145/362384.362685 |
| coopers-itu-1895 | Convention Proceedings, Wage Scales, and Mechanization Jurisdiction Ledgers (1885–1895) | FABRICATED | A composite "ledger" document from two unions; the ITU is real, but the document is not. The 50,000 / 60,000 figures have no source. |  |
| cowen-2013 | Average Is Over: Powering America Beyond the Age of the Great Stagnation | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| crafts-1985 | British Economic Growth during the Industrial Revolution | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| crafts-2012 | British relative economic decline revisited: the role of competition | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1016/j.eeh.2011.10.001 |
| crafts-2018 | Forging Ahead, Falling Behind and Fighting Back: British Economic Growth from the Industrial Revolution to the Financial Crisis | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| crouzet-1990 | Britain Ascendant: Comparative Studies in Franco-British Economic History | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| davies-1994 | The Economic Transformation of the Soviet Union, 1913–1945 | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| bundesbank-2024 | Monthly Report: Structural Transformation, Energy Costs and Industrial Competitiveness in Germany | MISATTRIBUTED | The Monthly Report is real; this article title is invented. Cite a specific Monatsbericht article. |  |
| eden-1797 | The State of the Poor: Or, An History of the Labouring Classes in England, from the Conquest to the Present Period | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| edgerton-2018 | The Rise and Fall of the British Nation: A Twentieth-Century History | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| elbaum-lazonick-1986 | The Decline of the British Economy | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| eloundou-2023 | GPTs are GPTs: an early look at the labor market impact potential of large language models | MINOR ERROR | Also published as Science 384(6702):1306–1308 (2024); cite that. The 80% / 10% claim is verified. | arXiv:2303.10130 |
| ensmenger-2010 | The Computer Boys Take Over: Computers, Programmers, and the Politics of Technical Expertise | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| eu-ai-act-2024 | Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act) | VERIFIED | Exists as cited; author, year, title and publisher match. | http://data.europa.eu/eli/reg/2024/1689/oj |
| evans-data-2024 | Global Developer Population and Demographic Study (2005–2024) | DOES NOT SUPPORT | Evans Data is real (~27M developers, 2023), but the 2005 baseline of 3.1M was not verified. Treat as unverified. |  |
| farid-2022 | Creating, using, misusing, and detecting deep fakes | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.54501/jots.v1i4.56 |
| feuerwerker-1977 | Economic Trends in the Republic of China, 1912–1949 | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| flath-2014 | The Japanese Economy | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| flink-1988 | The Automobile Age | DOES NOT SUPPORT | The book is real, but the "~165,000 mechanics by 1930" figure was not located in it. |  |
| ford-1922 | My Life and Work | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| frey-osborne-2017 | The future of employment: how susceptible are jobs to computerisation? | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1016/j.techfore.2016.08.019 |
| frontier-model-forum-2024 | Early Best Practices for Frontier AI Red-Teaming and Vulnerability Assessment | FABRICATED | The FMF does publish red-teaming issue briefs (frontiermodelforum.org), but this exact title was not found, and the ~45,000 red-teamers figure is not in any FMF publication. |  |
| gerschenkron-1962 | Economic Backwardness in Historical Perspective: A Book of Essays | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| github-octoverse-2024 | The State of the Octoverse 2024: Global Developer & Generative AI Coding Trends | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| goldfarb-2023 | Could machine learning be a general purpose technology? A comparison of emerging technologies using data from online job postings | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1016/j.respol.2022.104653 |
| goldin-katz-2008 | The Race between Education and Technology | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| goldin-sokoloff-1982 | Women, children, and industrialization in the early Republic: evidence from the manufacturing censuses | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1017/S0022050700028357 |
| gordon-2016 | The Rise and Fall of American Growth: The U.S. Standard of Living since the Civil War | DOES NOT SUPPORT | The book is real, but the "~130,000 horses in NYC/Chicago teamster networks" figure was not located in it. Check before use. |  |
| greenwald-2002 | Women, War, and Work: The Impact of World War I on Women Workers in the United States | MINOR ERROR | Greenwood Press, 1980; Cornell UP paperback, 1990. No 2002 edition. |  |
| gregory-1982 | Russian National Income, 1885–1913 | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| habakkuk-1962 | American and British Technology in the Nineteenth Century: The Search for Labour-Saving Inventions | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| haigh-2001 | Inventing information systems: the systems men and the computer, 1950–1968 | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.2307/3116556 |
| hall-soskice-2001 | Varieties of Capitalism: The Institutional Foundations of Comparative Advantage | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| hayami-tsubouchi-1989 | Economic and Demographic Development in Rice Producing Societies: Some Aspects of East Asian Economic History, 1500–1900 | MINOR ERROR | Leuven University Press, 1990 (Proceedings of the 10th International Economic History Congress). |  |
| herrigel-2010 | Manufacturing Possibilities: Creative Action and Industrial Recomposition in the United States, Germany, and Japan | MINOR ERROR | Just "2010"; drop the "[2012 edn.]". |  |
| hobsbawm-rude-1969 | Captain Swing | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| hounshell-1984 | From the American System to Mass Production, 1800–1932: The Development of Manufacturing Technology in the United States | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| huang-1990 | The Peasant Family and Rural Development in the Yangzi Delta, 1350–1988 | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| hughes-1983 | Networks of Power: Electrification in Western Society, 1880–1930 | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| hyde-1977 | Technological Change and the British Iron Industry, 1700–1870 | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| iab-2010 | IAB Internet Advertising Revenue Report (Full-Year 2010) | DOES NOT SUPPORT | The IAB/PwC 2010 revenue report is real, but it has no count of "~580,000 attribution analysts". |  |
| ibew-archives-1910 | Historical Lineman Casualty, Death-Benefit, and Local Union Membership Ledgers (1891–1910) | FABRICATED | Invented archival title. The IBEW is real, but no such ledger series is published. The ~45,000 linemen figure has no source. |  |
| ifr-2024 | World Robotics 2024: Industrial Robots | MINOR ERROR | IFR reports China at 51% of 2023 installations, not 52%. |  |
| imf-vietnam-2024 | Vietnam: 2024 Article IV Consultation—Press Release and Staff Report | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| icc-1925 | Thirty-Ninth Annual Report on the Statistics of Railways in the United States | MINOR ERROR | The ICC "Statistics of Railways" series is real; check the edition number (39th vs 38th) against the 1925 volume. |  |
| ito-hoshi-2020 | The Japanese Economy | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| jha-topol-2016 | Adapting to artificial intelligence: radiologists and pathologists as information specialists | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1001/jama.2016.17438 |
| jumper-2021 | Highly accurate protein structure prediction with AlphaFold | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1038/s41586-021-03819-2 |
| kalleberg-1987 | Work and Industry: Structures, Markets, and Processes | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| landes-1969 | The Unbound Prometheus: Technological Change and Industrial Development in Western Europe from 1750 to the Present | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| lazonick-1979 | Industrial relations and technical change: the case of the self-acting mule | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1093/oxfordjournals.cje.a035421 |
| lee-2018 | AI Superpowers: China, Silicon Valley, and the New World Order | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| levy-murnane-2004 | The New Division of Labor: How Computers Are Creating the Next Job Market | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| lin-2012 | Demystifying the Chinese Economy | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| lupton-2014 | Thinking with Type: A Critical Guide for Designers, Writers, Editors, & Students | MINOR ERROR | The 2nd revised and expanded edition is 2010. |  |
| maddison-2001 | The World Economy: A Millennial Perspective | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| meyer-1981 | The Five Dollar Day: Labor Management and Social Control in the Ford Motor Company, 1908–1921 | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| miller-2022 | Chip War: The Fight for the World's Most Critical Technology | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| mindell-2015 | Our Robots, Ourselves: Robotics and the Myths of Autonomy | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| meti-2024 | White Paper on Manufacturing Industries (Monodzukuri) | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| mokyr-1976 | Industrialization in the Low Countries, 1795–1850 | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| mokyr-2002 | The Gifts of Athena: Historical Origins of the Knowledge Economy | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| mokyr-2009 | The Enlightened Economy: An Economic History of Britain 1700–1850 | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| montgomery-1979 | Workers' Control in America: Studies in the History of Work, Technology, and Labor Struggles | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| moravec-1988 | Mind Children: The Future of Robot and Human Intelligence | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| mosk-2001 | Japanese Industrial History: Technology, Urbanization, and Economic Growth | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| mowery-rosenberg-1989 | Technology and the Pursuit of Economic Growth | DOES NOT SUPPORT | The book is real, but it covers US R&D institutions, not ice harvesting. The ~90,000 ice harvesters figure is not from it. |  |
| murmann-2003 | Knowledge and Competitive Advantage: The Coevolution of Firms, Technology, and National Institutions | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| musson-robinson-1969 | Science and Technology in the Industrial Revolution | DOES NOT SUPPORT | The book is real, but the "3x average mill wages" figure was not located in it. |  |
| nasscom-2024 | AI Adoption, Global Capability Centers (GCCs) & India IT-BPM Workforce Transformation Assessment | MISATTRIBUTED | NASSCOM publishes the Strategic Review and GCC reports; this title is invented. Cite the NASSCOM Strategic Review 2024. |  |
| nces-2024 | Digest of Education Statistics: Elementary, Secondary, and Postsecondary Faculty Counts | MINOR ERROR | The Digest is real. ~3.8M is the K-12 teacher count (public + private); faculty are additional. |  |
| ntma-2000 | Precision Machining & CNC Programming Workforce Benchmarking Survey | FABRICATED | No such NTMA survey found. The ~190,000 figure has no source. |  |
| nature-biotech-2021 | Structural proteomics, AlphaFold, and computational biology talent demand | FABRICATED | Nature Biotechnology 39(9) pp. 1031–1035 holds unrelated news items (Crossref ISSN 1087-0156). The ~85,000 figure has no source. | Crossref ISSN 1087-0156 issue check |
| naughton-2007 | The Chinese Economy: Transitions and Growth | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| nelson-1995 | Managers and Workers: Origins of the Twentieth-Century Factory System in the United States, 1880–1920 | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| noble-1984 | Forces of Production: A Social History of Industrial Automation | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| obrien-1996 | Path dependency, or why Britain became an industrialized and urbanized economy long before France | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1111/j.1468-0289.1996.tb00567.x |
| ohkawa-rosovsky-1973 | Japanese Economic Growth: Trend Acceleration in the Twentieth Century | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| panagariya-2008 | India: The Emerging Giant | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| peng-2023 | The impact of AI on developer productivity: evidence from GitHub Copilot | VERIFIED | Exists as cited; author, year, title and publisher match. | arXiv:2302.06590 |
| pma-1990 | US Photofinishing & Darkroom Processing Industry Statistical Report | FABRICATED | No such PMA statistical report found. The ~85,000 figure has no source. |  |
| polanyi-1966 | The Tacit Dimension | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| pomeranz-2000 | The Great Divergence: China, Europe, and the Making of the Modern World Economy | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| poor-law-commission-1834 | Report from His Majesty’s Commissioners for Inquiring into the Administration and Practical Operation of the Poor Laws & Yorkshire Woollen Cloth Returns | MISATTRIBUTED | The 1834 Poor Law Report is real; the appended "Yorkshire Woollen Cloth Returns" is invented. |  |
| rawski-1989 | Economic Growth in Prewar China | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| rhodium-group-2024 | Overcapacity at the Gate: China's Industrial Policy, Clean Tech & EV Supply Chain Dominance | MINOR ERROR | The report is real (rhg.com/research/overcapacity-at-the-gate, 26 Mar 2024), but the subtitle is invented. Verify the EV/solar percentages. | https://rhg.com/research/overcapacity-at-the-gate |
| rodrik-2016 | Premature deindustrialization | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1007/s10887-015-9122-3 |
| rolt-1965 | Tools for the Job: A Short History of Machine Tools | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| roy-2011 | The Economic History of India, 1857–1947 | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| russell-2019 | Human Compatible: Artificial Intelligence and the Problem of Control | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| saito-2010 | Pre-modern economic growth revisited: Japan and the West | MINOR ERROR | LSE GEHN Working Paper No. 16/05 (2005), not 2010. |  |
| salzman-1989 | Computer-aided design: limitations in automating design and drafting | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1109/17.40978 |
| schivelbusch-1986 | The Railway Journey: The Industrialization of Time and Space in the 19th Century | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| sia-2024 | SIA Factbook & Global Semiconductor Fabrication Workforce Survey (2008–2024) | MISATTRIBUTED | The SIA Factbook is real; the "Fabrication Workforce Survey 2008–2024" is invented. |  |
| sen-dreze-2013 | An Uncertain Glory: India and Its Contradictions | MINOR ERROR | Author order is Drèze, J. & Sen, A. |  |
| shannon-1948 | A mathematical theory of communication | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1002/j.1538-7305.1948.tb01338.x |
| simmons-1991 | The Victorian Railway | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| sinn-2023 | Green transitions, energy costs, and structural challenges in German manufacturing | FABRICATED | No ifo/CESifo piece with this title found. Untraceable. Replace with a real Sinn or ifo publication, or drop it. |  |
| smil-2001 | Enriching the Earth: Fritz Haber, Carl Bosch, and the Transformation of World Food Production | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| stack-overflow-2022 | 2022 Developer Survey: Global Programming Workforce & Tooling Demographics | DOES NOT SUPPORT | The survey is real (survey.stackoverflow.co/2022), but it is a ~70k-respondent sample and contains no global population count of ~2.8M juniors. |  |
| standage-1998 | The Victorian Internet: The Remarkable Story of the Telegraph and the Nineteenth Century’s On-line Pioneers | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| stanford-hai-2024 | The AI Index 2024 Annual Report | VERIFIED | Exists as cited; author, year, title and publisher match. | https://aiindex.stanford.edu/report/ |
| susskind-2019 | Online Courts and the Future of Justice | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| taylor-1911 | The Principles of Scientific Management | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| thompson-1963 | The Making of the English Working Class | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| thompson-1967 | Time, work-discipline, and industrial capitalism | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1093/past/38.1.56 |
| tilly-1991 | Germany | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| tombesi-2001 | A true south for design? The new international division of labour in architecture | VERIFIED | Exists as cited; author, year, title and publisher match. | https://doi.org/10.1017/S1359135501001191 |
| tomlinson-1993 | The Economy of Modern India, 1860–1970 | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| topol-2019 | Deep Medicine: How Artificial Intelligence Can Make Healthcare Human Again | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| trendforce-2024 | Global Semiconductor Foundry Market Share, CoWoS Packaging & HBM Supply Analysis | MISATTRIBUTED | TrendForce is real, but the report title is composite. Its foundry share press releases are real; cite a specific one. |  |
| uk-dsit-2024 | Artificial Intelligence Sector Study 2023/2024 & AI Safety Institute Metrics | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| uaw-archives-1975 | Automotive Body-Shop Spot-Welding & Automation Impact Records (1970–1980) | FABRICATED | Invented record series. The Reuther Library is real. The ~160,000 spot-welders figure has no source. |  |
| us-census-bls-1900-2024 | Historical Census of Population (1900–1930), Census of Business, & BLS Occupational Employment and Wage Statistics / Occupational Outlook Handbook (1970–2024) | MISATTRIBUTED | A generic composite of real series. Cite specific census volumes and tables. |  |
| vaswani-2017 | Attention is all you need | VERIFIED | Exists as cited; author, year, title and publisher match. | arXiv:1706.03762 |
| von-tunzelmann-1978 | Steam Power and British Industrialization to 1860 | DOES NOT SUPPORT | The book is real, but the "~45,000 certified steam stokers" figure is not in it ("certified" is anachronistic). |  |
| white-house-eo-14110-2023 | Executive Order 14110: Safe, Secure, and Trustworthy Development and Use of Artificial Intelligence | MINOR ERROR | 88 Fed. Reg. 75191 (1 Nov 2023); signed 30 Oct 2023. Revoked Jan 2025, so note that. | https://www.federalregister.gov/d/2023-24283 |
| womack-1990 | The Machine That Changed the World: The Story of Lean Production | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| world-bank-1993 | The East Asian Miracle: Economic Growth and Public Policy | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| world-bank-2024 | India Development Update & Global Business Process Outsourcing (BPO) Labor Outlook | MISATTRIBUTED | The India Development Update is real; the "Global BPO Labor Outlook" is invented. The ~4.5M BPO agents figure has no source. |  |
| zuboff-1988 | In the Age of the Smart Machine: The Future of Work and Power | VERIFIED | Exists as cited; author, year, title and publisher match. |  |
| zuboff-2019 | The Age of Surveillance Capitalism: The Fight for a Human Future at the New Frontier of Power | DOES NOT SUPPORT | The book is real, but it is not about SEO professions. Weak fit. |  |

## Fabricated and misattributed entries, with the app sections that use them

- **aiga-1998** (FABRICATED): Skill Matrix (Era III: Physical Paste-Up Graphic Designer to Desktop Publisher)
- **aba-2023-2024** (MISATTRIBUTED): Skill Matrix (Era IV: Entry-Level Legal Discovery Review, Corporate Attorney to Algorithmic Negotiator)
- **acr-2024** (MISATTRIBUTED): Skill Matrix (Era IV: Diagnostic Radiologist to Clinical Decision Partner)
- **ama-2024** (FABRICATED): Skill Matrix (Era IV: Commercial Copywriter to Context Director)
- **asta-2010** (FABRICATED): Skill Matrix (Era III: Retail Travel Agent to Online Logistics Specialist)
- **att-archives-1920** (FABRICATED): Skill Matrix (Era II: Manual Telegraphy to PBX Switchboard Routing)
- **avia-2024** (FABRICATED): Skill Matrix (Era IV: Embodied Autonomous Fleet Tele-Operations & Edge Triage)
- **bok-2024** (MISATTRIBUTED): Wealth of Nations (Era IV: South Korea)
- **fed-bulletin-1985** (MISATTRIBUTED): Skill Matrix (Era III: Bank Branch Ledger Reconciliation & Cash Sorting)
- **british-iron-1850** (FABRICATED): Skill Matrix (Era I: Blacksmithing to Industrial Toolmaking, Puddling Furnace Iron Manipulation)
- **broadberry-guan-li-2018** (DOES NOT SUPPORT): Wealth of Nations (Era I: Qing China)
- **c2pa-ieee-2024** (MISATTRIBUTED): Skill Matrix (Era IV: Digital Provenance Authentication & Deepfake Forensics)
- **coopers-itu-1895** (FABRICATED): Skill Matrix (Era II: Artisanal Barrel Cooperage, Manual Linotype & Hand-Compositor Typesetting)
- **bundesbank-2024** (MISATTRIBUTED): Wealth of Nations (Era IV: Germany)
- **evans-data-2024** (DOES NOT SUPPORT): Skill Matrix (Era III: Full-Stack Software Engineering ~3.1M devs; Era IV: AI Systems Architect ~4.2M senior engineers)
- **flink-1988** (DOES NOT SUPPORT): Skill Matrix (Era II: Internal Combustion Fleet Diagnostician)
- **frontier-model-forum-2024** (FABRICATED): Skill Matrix (Era IV: Adversarial AI Red-Teaming & Safety Alignment)
- **gordon-2016** (DOES NOT SUPPORT): Skill Matrix (Era II: Horse Drayage & Urban Teamster Driving)
- **iab-2010** (DOES NOT SUPPORT): Skill Matrix (Era III: Search Engine Optimization & Digital Performance Marketing)
- **ibew-archives-1910** (FABRICATED): Skill Matrix (Era II: High-Voltage Electrical Lineman ~45,000 linemen)
- **mowery-rosenberg-1989** (DOES NOT SUPPORT): Skill Matrix (Era II: Natural Ice Harvesting & Saw Packing)
- **musson-robinson-1969** (DOES NOT SUPPORT): Skill Matrix (Era I: Millwrighting to Stationary Steam Engineering)
- **nasscom-2024** (MISATTRIBUTED): Wealth of Nations (Era IV: India Cognitive Automation Exposure & GCC Pivot)
- **ntma-2000** (FABRICATED): Skill Matrix (Era III: Manual Lathe Operator to CNC Programmer ~190,000 workers)
- **nature-biotech-2021** (FABRICATED): Skill Matrix (Era IV: AI-Driven Synthetic Biology & Protein Engineering)
- **pma-1990** (FABRICATED): Skill Matrix (Era III: Darkroom Chemical Photo Processing & Retouching ~85,000 techs)
- **poor-law-commission-1834** (MISATTRIBUTED): Skill Matrix (Era I: Manual Cloth Cropping & Shearing, Sickle Reaping & Flail Threshing)
- **sia-2024** (MISATTRIBUTED): Skill Matrix (Era III: Semiconductor Photolithography & Cleanroom Processing ~110,000 engineers)
- **sinn-2023** (FABRICATED): Wealth of Nations (Era IV: Germany)
- **stack-overflow-2022** (DOES NOT SUPPORT): Skill Matrix (Era IV: Boilerplate Syntax Scripting & Routine Coding)
- **trendforce-2024** (MISATTRIBUTED): Wealth of Nations (Era IV: Taiwan >90% leading-edge AI chips, South Korea)
- **uaw-archives-1975** (FABRICATED): Skill Matrix (Era III: Manual Automotive Spot-Welding ~160,000 welders)
- **us-census-bls-1900-2024** (MISATTRIBUTED): Skill Matrix (Era II: Teamsters, Comptometer Clerks, Assembly Workers, Auto Mechanics); Skill Matrix (Era III: Typists 8.5%, Drafters 1.5%, Software Devs 2.5%); Skill Matrix (Era IV: Commercial Illustrators, Medical Transcriptionists)
- **von-tunzelmann-1978** (DOES NOT SUPPORT): Skill Matrix (Era I: Stationary Boiler Stoking & Steam Pressure Regulation)
- **world-bank-2024** (MISATTRIBUTED): Skill Matrix (Era IV: First-Tier Inbound Customer Support Scripting ~4.5M BPO agents); Wealth of Nations (Era IV: India)
- **zuboff-2019** (DOES NOT SUPPORT): Skill Matrix (Era III: Search Engine Optimization & Digital Performance Marketing)

## Strongest real sources to build the redesigned story on

- Autor, Levy & Murnane (2003) QJE: the routine/non-routine task framework.
- Autor, Katz & Kearney (2006) AER P&P: job polarization.
- Acemoglu & Restrepo (2019) JEP: displacement vs. reinstatement. (2020) JPE: robots and jobs (0.2 pp employment / 0.42% wages per robot per 1,000 workers).
- Frey & Osborne (2017) TFSC: 47% high-risk; three engineering bottlenecks.
- Eloundou et al. (2023/2024 Science): about 80% of workers have at least 10% of tasks exposed to LLMs.
- Brynjolfsson, Li & Raymond (2023/QJE 2025): +14% productivity overall, +34% for novices. Peng et al. (2023): Copilot users finished a coding task 55.8% faster.
- Goldin & Katz (2008): the race between education and technology.
- Allen (2009) high-wage economy; Mokyr (2002, 2009); Crafts (1985); Habakkuk (1962); Pomeranz (2000); Broadberry et al. JEH papers.
- Bolt & van Zanden (2020) Maddison Project, plus Maddison (2001): all GDP figures should come from here.
- Bessen (2015): ATMs and bank tellers (pair with BLS teller counts).
- Polanyi (1966), Moravec (1988), Brynjolfsson (2022) 'Turing Trap', Levy & Murnane (2004).
- Primary sources: Taylor (1911), Ford (1922; 93-minute chassis), Meyer (1981; ~370% turnover), Thompson (1963, 1967), Hobsbawm & Rudé (1969).
- For headcounts: use BLS OEWS / historical Census occupation tables (IPUMS) in place of the fabricated association reports.
