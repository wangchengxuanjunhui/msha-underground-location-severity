# -*- coding: utf-8 -*-
"""Build the Gate B adversarial re-review prompts (4 vendors, 4 roles) for the
Chinese submission manuscript v7 of round-016 candidate 1
(MSHA underground injury location composition and within-location severe share,
United States, 2000-2024 / primary window 2005-2024).
Target journal: 矿业安全与环保 (Mining Safety & Environmental Protection).
v7 is the revision that implements the three P1 items and three optional P2
items adjudicated from the v6 Gate B initial review."""
import hashlib
import os

STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-MSHA地下位置方法"
MS = os.path.join(STAGE3, "Manuscript_zh_v7_矿业安全与环保.md")
OUT_DIR = STAGE3

COMMON = """You are a peer reviewer conducting a Gate B adversarial re-review for 矿业安全与环保 \
(Mining Safety & Environmental Protection, ISSN 1008-4495, CN 50-1062/TD; Chinese bimonthly \
journal: 全国中文核心期刊（北大核心）, 中国科技核心期刊, RCCSE 中国核心学术期刊; Chinese-language \
journal with no JCR or 中科院 quartile; scope: coal and non-coal mine safety technology and mine \
environmental protection technology, including mine gas and coal-gas outburst prevention, mine \
ventilation and fire prevention, industrial dust and explosion prevention, mine rescue, mine \
water hazards, strata control and roadway support, safety and environmental monitoring, \
geophysics and geotechnical engineering, safety management and evaluation; columns include \
安全管理 and 事故分析, and the journal has published accident-statistics papers such as 张培森等 2022, \
赵丽娟等 2024 and 曹偈 2024). The manuscript below is the Chinese submission manuscript v7 prepared \
for 矿业安全与环保 under its Guide for Authors (read 2026-12-27): full text 6,000-8,000 字 \
including Chinese and English abstracts, keywords, references and author bio; Chinese abstract at \
least 350 字 with 目的、方法、结果、结论 four elements and one-to-one English translation; title \
within 20 Chinese characters; 6-8 keywords; references preferably 20 or more with bilingual \
entries (Chinese references with an English version) in GB/T 7714-2015 sequential order of first \
appearance; all figure and table source files packaged as attachments at submission; author order \
cannot be changed after submission. The official Guide for Authors contains no first-author \
academic status restriction (checked 2026-12-27), so this manuscript lists Chengxuan Wang (王呈瑄) \
as first author and Weihua Yang (杨卫华) as second author and corresponding author \
(corresponding e-mail 16263597@cumt.edu.cn). Be concrete, terse, and evidence-grounded; do not \
invent literature or numbers. Respond in English; quote short Chinese phrases from the manuscript \
where useful.

STUDY SUMMARY: A descriptive ecological analysis of United States underground mine injuries using \
the Mine Safety and Health Administration (MSHA) Open Government Data files Accidents and \
MinesProdYearly (30 CFR Part 50 reports), 2000-2024 (2025 and 2026 excluded as incomplete and \
delayed). Accidents 2000-2024 = 265,442 records; injury definition DEGREE_INJURY_CD in 01-07 and \
10 = 232,721; SUBUNIT = UNDERGROUND = 78,451 (33.71%); severe = 01 death + 02 permanent total or \
partial disability = 1,218 (1.55%), of which 01 death = 430 (0.55%). Primary window 2005-2024: \
55,221 underground injuries, 893 severe (1.62%, 95% CI 1.52-1.73), 313 deaths (0.57%, 0.51-0.63), \
47,304 coal (85.66%) and 7,917 metal/non-metal (14.34%). UG_LOCATION_CD has 8 categories annually \
(LAST OPEN CROSSCUT, FACE, INTERSECTION, VERTICAL SHAFT, SLOPE/INCLINED SHAFT, UNDERGROUND \
SHOP/OFFICE, OTHER, NOT MARKED) with rows summing to the annual underground total and no missing or \
illegal codes. A coding break in 2000-2004: LAST OPEN CROSSCUT 0/1/2 in 2000/2001/2002, 317 in \
2003, 1,571 in 2004, 1,851 in 2005, while OTHER fell 1,727 to 3 and NOT MARKED fell 942 to 4; \
2005-2024 is therefore the primary window for composition, association and stratified analysis, \
with 2000-2024 used only for rate trends and alternative-window sensitivity. UG_MINING_METHOD has \
8 categories including NO VALUE FOUND; in the primary window mining method is missing for 3,332 \
(6.03%), 66.4% of them in LAST OPEN CROSSCUT and 17.7% in FACE. Work-hour denominator: \
MinesProdYearly SUBUNIT_CD 01 ANNUAL_HRS, 2000-2024 total 2,320,935,085 hours; 2000 88,305,822 and \
2024 73,363,095 (-16.9%). No work-hour denominator exists at location level so no location-specific \
rate is computed. Methods: location composition (denominator = all primary-window underground \
injuries), within-location severe share (numerator 01+02) and fatal share (numerator 01) with \
Wilson 95% CIs; 8x2 chi-square and Cramer's V, 6x2 after excluding OTHER and NOT MARKED, 2x2 \
chi-square, Fisher exact test and prevalence ratio versus FACE with Bonferroni correction over 5 \
main comparisons; location x accident classification and location x mining method contingency \
tables; coal vs metal/non-metal stratification and location x mine-type interaction via logistic \
likelihood ratio test (6 main locations, n=55,156); roof/rib falls (FALL OF ROOF OR BACK + FALL OF \
FACE/RIB/PILLAR/SIDE/HIGHWALL) by location, method and year with log-linear trend; injury rate per \
200,000 work-hours = annual underground injuries / annual underground hours x 200,000, log-linear \
annual change and Poisson with log annual hours offset; location share trends via 2005-2024 \
Poisson regression of location counts on year with log annual underground total as offset; eight \
sensitivity analyses S1-S8. Key results: LAST OPEN CROSSCUT 22,765 (41.23%) and FACE 20,579 \
(37.27%) = 78.49%; INTERSECTION 6,091 (11.03%), severe 157 (2.58%, 2.21-3.01) = 1.632 times FACE \
325 (1.58%) (Katz 95% CI 1.352-1.970, 2x2 chi-square p=2.78e-07, Bonferroni p=1.39e-06, Fisher \
p=3.75e-06), fatal share 1.17% (71) highest among the six main locations; 8x2 chi-square 109.613 \
(df 7, p=1.10e-20, V=0.0446) and 6x2 48.228 (df 5, p=3.19e-09, V=0.0296); LAST OPEN CROSSCUT vs \
FACE prevalence ratio 0.843 (95% CI 0.721-0.984, uncorrected p=0.0308, Bonferroni p=0.1538, \
Fisher adjusted p=0.1643); the two Cramer's V are small. Mining methods (text only in v7): \
Continuous Mining 34,956 (63.30%, severe 1.53%, 168 deaths), Longwall 8,243 (14.93%, 1.69%, 49 \
deaths), Conventional Stoping 4,467 (8.09%, 1.90%, 37 deaths); all remaining categories below \
4,000, Caving highest severe share (240, 3.75%, 7 deaths); location x accident classification \
chi-square 7,655.955 (df 182, p<0.001, V=0.1407); location x method 7,282.360 (df 49, p<0.001, \
V=0.1373). Fatal classification composition: INTERSECTION 71 deaths - ignition or explosion of gas \
or dust 26 (36.62%), powered haulage 24 (33.80%), roof fall 13 (18.31%); FACE 97 deaths - roof \
fall 32 (32.99%), face/rib fall 26 (26.80%); LAST OPEN CROSSCUT 111 deaths - powered haulage 40 \
(36.04%). Top classifications: FACE material handling 5,369 and machinery 3,904; LAST OPEN \
CROSSCUT material handling 7,396 and slip 3,693; INTERSECTION material handling 2,003 and powered \
haulage 946. Roof/rib falls 2005-2024 = 7,247 (severe 164, deaths 100): FACE 4,566 (63.01%), LAST \
OPEN CROSSCUT 1,607 (22.17%), INTERSECTION 613 (8.46%); Continuous Mining 5,186 (71.56%), \
Longwall 770 (10.63%); 670 in 2005 to 187 in 2024, log-linear annual change -8.323% (-9.609 to \
-7.018, R2=0.9026). Rates: underground injuries 5,426 (2000) to 1,630 (2024) = -70.0%; hours \
-16.9%; rate 12.289 to 4.444 = -63.8%; log-linear annual change -3.96% (-4.45 to -3.47, R2=0.9206, \
p=3.79e-14); Poisson offset -4.354% (-4.457 to -4.251); sensitivity 2000-2019 -4.629%, excluding \
2020 -3.942%, 2005-2024 -3.084%; 2020 injuries 1,441, severe 28 (1.94%). Location share Poisson \
trends 2005-2024: LAST OPEN CROSSCUT -1.525% (-1.763 to -1.286, p=1.98e-35), FACE +0.530% (0.281 \
to 0.780, p=2.96e-05), INTERSECTION +1.053% (0.596 to 1.512, p=5.98e-06), VERTICAL SHAFT +5.260% \
(4.570 to 5.956, p=1.32e-52), SLOPE/INCLINED SHAFT +1.432% (0.610 to 2.260, p=6.10e-04), \
SHOP/OFFICE +0.292% (-0.772 to 1.367, p=0.592). Mine-type: coal 47,304 vs metal/non-metal 7,917, \
location distribution chi-square 3,655.177 (df 7, p<0.001, V=0.2573); coal INTERSECTION 2.65% \
(n=5,474) vs FACE 1.53%; metal/non-metal 1.94% (n=617) vs 1.92%; interaction LRT 7.95 (df 5, \
p=0.1590, n=55,156). Sensitivity S1-S8 (Table 4): S1 exclude NOT MARKED 55,202 (severe 1.61%, 890 \
severe), S2 exclude missing method 51,889 (1.61%; INTERSECTION 11.38%, 2.59%; FACE 38.52%, 1.58%), \
S3a coal only 47,304 (1.57%, 245 deaths; INTERSECTION 11.57%, 2.65%; FACE 38.45%, 1.53%), S3b \
metal/non-metal only 7,917 (1.88%, 68 deaths; INTERSECTION 7.79%, 1.94%; FACE 30.19%, 1.92%), S4 \
exclude 2020 53,780 (1.61%, 306 deaths; 10.99%/2.59%; 37.31%/1.56%), S5 near-face combined 43,344 \
(1.45%, CI 1.34-1.57, 78.49%), S6 window 2004-2024 59,212 (1.59%, 329 deaths; 11.01%/2.56%; \
37.33%/1.56%), S7 exclude OTHER and NOT MARKED 55,156 (1.60%, 313 deaths; 11.04%/2.58%; 37.31%/ \
1.58%), S8 broad severe 01-04 55,221 (56.72%; INTERSECTION 61.30%, FACE 56.77%, LAST OPEN \
CROSSCUT 56.62%). In five scenarios (S1, S2, S4, S6, S7) INTERSECTION severe share stays 2.56-2.59% \
and FACE 1.56-1.58%. All deterministic Python 3.14; analysis plan pre-locked in stage 2; eight \
sensitivity analyses pre-specified.

V7 METADATA: 266 lines, 34,780 bytes, 21,776 characters, 19,409 non-space characters, SHA-256 \
3687efb207ff321970299c04c92b93d49e02d6293f4a847e7aeea8609ad80682. Chinese title 美国地下矿山井下伤害位置构成与严重占比 \
(19 Chinese characters, within the 20-character limit), English title Location composition and \
severe injury share of underground injuries in United States underground mines, 2005-2024. \
Chinese abstract 442 Chinese characters (non-space 723, four elements 【目的】【方法】【结果】【结论】, \
>=350 字 requirement), English abstract about 265 words. 6 Chinese and English keywords (zh: 安全工程， \
地下矿山，井下伤害，发生位置，严重占比，采矿方法; en: Safety engineering; Underground mine; \
Underground injury; Injury location; Severe injury share; Mining method). 4 main tables \
(Table 1 location composition, severe and fatal shares, Wilson 95% CIs, coal share, note with the \
eight-location English-Chinese code mapping; Table 2 Panel A pairwise comparison versus FACE with \
severe prevalence ratio, Katz 95% CI, 2x2 chi-square p, Fisher adjusted p, Bonferroni p for the 5 \
main comparisons, Panel B global tests and coal vs metal/non-metal strata; Table 3 Panel A injury \
rate trends 2000-2024, Panel B location share Poisson trends 2005-2024; Table 4 sensitivity \
analyses S1-S8 with S3a/S3b separate rows) and 3 figures with Chinese and English captions \
(Figure 1 location composition and annual counts; Figure 2 severe shares and fatal classification \
composition; Figure 3 injury rate and location share annual change). 20 references in \
first-appearance order 1-20 all cited, bilingual entries for Chinese references, with 3 journal \
self-citations [2] 张培森等 2022, [3] 赵丽娟等 2024, [4] 曹偈 2024 (all 矿业安全与环保), reference \
[1] the MSHA data source, [20] the STROBE statement; 3 new English severity references [15] Erol \
2025, [16] Baraza et al 2023, [17] Uakhitova et al 2026. Authors: Chengxuan Wang (王呈瑄, first \
author, ORCID 0009-0002-9609-2968) and Weihua Yang (杨卫华, second author and corresponding author, \
ORCID 0000-0002-2849-2786), School of Safety Engineering, China University of Mining and \
Technology, Xuzhou 221116, with first-author bio and declarations (ethics: public aggregated data, \
not applicable; data and code availability: public GitHub repository \
https://github.com/wangchengxuanjunhui/msha-underground-location-severity plus MSHA public source \
and local cache download date 2026-12-26 with docs/data_manifest.md SHA-256 list; competing \
interests none; funding none; author contributions; AI-use disclosure).

V6 PROVENANCE: v6 was a recompressed version prepared for 矿业安全与环保 from v5 \
(Manuscript_zh_v5_中国安全科学学报.md, 45,765 bytes, 22,733 字, 5 tables, 17 references) after \
round-016 candidate 2 already had a submission under review at 中国安全科学学报 (same journal \
pending rule) and 安全与环境学报 also had a pending submission. v6 word-like count 7,970; v6 \
Gate B initial review (four vendors: deepseek-v4-pro adversarial, Qwen3.6-27B verification, \
glm-4-flash independent third, Kimi-K2.6 additional) found no P0, confirmed all v4/v5 fixes, and \
adjudicated three P1 items plus three optional P2 items for v7. Earlier v4 Gate B fixes retained: \
(a) coal-driven wording softened to a numerical description with interaction p=0.1590 (Chinese \
abstract, English abstract, conclusion item 2); (b) Table 2 note states the Katz 95% CIs are not \
multiple-comparison corrected and 2.2 repeats the Bonferroni/Fisher correction; (c) FACE reference \
row in Table 2 Panel A; (d) Chinese abstract "六类主要位置最高"; (e) 1.1 states STROBE 31/31; \
(f) three journal self-citations [2]-[4] in bilingual form cited in the introduction; (g) \
references 1-20 in first-appearance order; (h) author order Chengxuan Wang first, Weihua Yang \
second and corresponding, first-author bio.

V7 CHANGES (the revision under this re-review): v7 was generated from v6 (v6 SHA-256 dcecdb3d...) \
with only the adjudicated changes; all main result numbers, tables, figures and references are \
unchanged. Implemented P1 items: (1) D-P1-1: the Chinese abstract now reads "该差异在数值上主要见于煤矿" \
(adding the 在数值上 qualifier), matching the English abstract "numerically concentrated" and \
conclusion item 2 "该错位在数值上主要见于煤矿层，交互检验p=0.1590未达显著"; (2) K-P1-1: section 2.1 \
and 3.1 now consistently say the fatal share is highest among the six main locations ("在六类主要位置中最高" / \
"为六类主要位置最高"), no longer "八类位置中最高"; (3) K-P1-2: the Table 2 note now reads "Panel B仅含六类主要位置，\
不含OTHER与NOT MARKED（煤矿53例，金属非金属12例）". Implemented optional P2 items: (4) D-P2-1: section 2.3 \
now states the method composition uses all 55,221 injuries as denominator, including 3,332 missing \
(6.03%), and that Caving (240 cases) is a small count; (5) D-P2-2: the Table 1 note now lists the \
English-Chinese mapping of the eight location codes; (6) K-P2-2: the English abstract now reads \
"rose at a relative annual rate of 1.053%" and "fell at 1.525%". To stay within the journal's \
6,000-8,000 字 limit, redundant wording and English figure-caption explanations were compressed \
without deleting any number, conclusion or qualifier; word-like count 7,970 -> 7,995; line count \
stays 266.

GATE EVIDENCE FOR v7: numbers audit (check_v7_numbers.py, 73 assertions PASS / 0 FAIL): Table 1 \
nine rows, Table 2 Panel A six rows including the FACE reference row and Katz CI recomputation, \
Panel B six rows with the 53/12 difference recomputed (coal 47,251 + 53 = 47,304; metal/non-metal \
7,905 + 12 = 7,917; 53 + 12 = 65 = OTHER 46 + NOT MARKED 19), Table 3 two panels, Table 4 nine \
rows all matched to stage 2 results_stage2.json and recomputed; body numeric tokens 392, only 53 \
new versus v6 and none deleted; Chinese abstract 442 hanzi / 723 non-space; English abstract 16 \
key tokens; conclusion 17 key tokens; title 19 hanzi; word-like 7,995; keywords 6; references 20 \
in first-appearance order 1-20; 3 self-citations bilingual; no semicolon, dash, quote or ellipsis \
issues; STROBE checklist v7 (Chinese) Reported 31, Partial 0, Not applicable 3 (31/31 applicable = \
100%); writing_check pass (19,409 non-space chars, 0 quotation marks, 0 dashes, 0 semicolons, 0 \
ellipsis, no AI-tone words); gate_text FAIL 0 / WARN 0; writing-gate PASS (AI rate 50.1 low, 0 \
blocking, 0 warnings, 2 non-blocking defensive items); paper_quality_gate PASS 100/100 (innovation \
40/40, academic 30/30, quality 30/30); figures 600 dpi PNG + TIFF with source CSV and captions; \
public repository https://github.com/wangchengxuanjunhui/msha-underground-location-severity. NOT \
YET DONE: typesetting for 矿业安全与环保 (5号字 16磅行距, three-line tables, double-column, 6-8 \
pages), Gate A page-by-page visual check on the typeset file, Gate C mechanical check on typeset \
output, figure/table source attachment package, submission.

"""

INSTRUCTIONS = """INSTRUCTIONS (this is a RE-REVIEW of the revised v7 manuscript after the v6 Gate B \
initial review):
1. Answer the FOUR gate questions explicitly, each in 2-4 sentences:
   1. Contribution in one sentence: is it supported by the evidence actually shown?
   2. How much stronger is it than the simplest reasonable benchmark (e.g., a plain table of the raw \
MSHA injury counts and severity shares by location, or the raw annual time series that the \
manuscript itself reports), and does the main analysis contain the appropriate comparison?
   3. Do the conclusions exceed what the evidence supports (especially any causal, policy, "first", \
"prevention priority", "mismatch", "concentration", "coal-driven", trend, rank, or under-reporting \
claim)?
   4. Would 矿业安全与环保 send it for review / accept its scope, and what would reviewers demand? \
Consider that this is a United States multi-decade administrative accident-record analysis in a \
Chinese mine-safety engineering journal with no China data except three journal self-citations and \
a China procedural paragraph, and that the journal requires 6,000-8,000 字, title <=20 Chinese \
characters, abstract >=350 字, 20+ bilingual references, and upload of figure/table source files.
2. Verify the v7 revision independently. State explicitly whether any P0 remains (if none, say "No \
P0 remains"), and for each of the following state FIXED / NOT KEPT / NOT FIXED with quoted \
evidence:
   - D-P1-1: Chinese abstract now reads "该差异在数值上主要见于煤矿", consistent with the English abstract \
(numerically concentrated) and conclusion item 2;
   - K-P1-1: section 2.1 and 3.1 consistently state the fatal share is highest among the six main \
locations (no remaining "八类位置中最高" statement);
   - K-P1-2: Table 2 note states Panel B covers only the six main locations and excludes OTHER and \
NOT MARKED (coal 53 cases, metal/non-metal 12 cases);
   - D-P2-1: section 2.3 states the method composition denominator is all 55,221 cases including \
3,332 missing (6.03%) and flags Caving (240 cases) as a small count;
   - D-P2-2: Table 1 note lists the Chinese mapping of the eight English location codes;
   - K-P2-2: English abstract states 1.053% and 1.525% as relative annual rates;
   - no regression from the v6->v7 compression and edits: check that all main result numbers, \
tables, figures, references [1]-[20], author order, corresponding e-mail, first-author bio, STROBE \
31/31 sentence, three journal self-citations [2]-[4], and the word-like count (7,995, within \
6,000-8,000) are preserved, and that the Chinese abstract (442 hanzi / 723 non-space) still sits in \
one-to-one correspondence with the English abstract.
3. List any remaining problems as P0 (must fix before submission; fatal to credibility or journal \
acceptance), P1 (should fix; material weakness), P2 (optional improvement), each item tight and \
concrete. If there is no P0, say so explicitly. Judge whether any v7 edit introduced a new error, \
overclaim or internal contradiction (for example, whether "在数值上" adequately tempers the coal \
statement given interaction p=0.1590, whether "六类主要位置中最高" is used consistently everywhere \
OTHER and NOT MARKED are excluded, whether the Table 2 note's 53 and 12 cases match 47,304 - \
47,251 and 7,917 - 7,905, and whether "relative annual rate" is consistent with the Poisson share \
model).
4. Check the manuscript against its own reported evidence: abstract numbers (Chinese vs English) vs \
text vs Tables 1-4; location counts and sums (55,221 = 22,765 + 20,579 + 6,091 + 2,722 + 1,879 + \
1,120 + 46 + 19; 893 severe and 313 deaths rows; 43,344 = 22,765 + 20,579; 49,435 = 22,765 + \
20,579 + 6,091 = 89.52%; coal 47,304 + metal/non-metal 7,917 = 55,221; Table 2 Panel B sums coal \
47,251 in the six main rows, metal/non-metal 7,905, difference 53 and 12 in OTHER/NOT MARKED); \
severe shares (157/6,091 = 2.58%, 325/20,579 = 1.58%, 303/22,765 = 1.33%, ratio 1.632 and 0.843; \
deaths 71/6,091 = 1.17%, 97/20,579 = 0.47%, 111/22,765 = 0.49%; 26/71 = 36.62%, 24/71 = 33.80%, \
13/71 = 18.31%, 32/97 = 32.99%, 26/97 = 26.80%, 40/111 = 36.04%); Katz CI arithmetic (SE = sqrt(1/a \
- 1/n1 + 1/b - 1/n2), exp(ln PR +/- 1.96 SE)); Wilson CI arithmetic where checkable; chi-square \
degrees of freedom and values; Bonferroni p = 5 x raw p; raw Fisher p 7.50e-07 x 5 = 3.75e-06; \
log-linear and Poisson annual changes and their CI (12.289 to 4.444 = -63.8%, 5,426 to 1,630 = \
-70.0%, hours -16.9%); 2005->2024 percentage changes; 2020 numbers (1,441; 28 = 1.94%); \
sensitivity scenario counts and shares; roof/rib 7,247 = 4,566 + 1,607 + 613 + 461 and 63.01% = \
4,566/7,247; 2.4's 670 to 187 and log-linear -8.323% with R2=0.9026; whether 六类主要位置 is \
applied consistently where OTHER and NOT MARKED are excluded; references 1-20 first-appearance \
order and self-citation placement; whether 20 references satisfy the journal's 20+ requirement and \
bilingual entries; whether the title (19 Chinese characters), abstract (442 Chinese characters), \
word-like count (7,995) and 4 tables/3 figures fit the journal's 6,000-8,000 字 and 6-8 page \
allowance; whether the remaining typesetting/Gate A/Gate C/source-file attachment steps are \
acceptance risks. Do NOT invent literature or numbers. Quote short Chinese phrases where useful.
5. Finally give: Verdict = Accept / Minor revision / Major revision / Reject (before submission), \
and the top 3 concrete fixes (or state that no further mandatory fix is needed).

Keep the whole answer under 1500 words. Required structure:
## Answers to four gate questions
## v7 revision verification and regression check
## Problems (P0 / P1 / P2)
## Verdict
## Top 3 fixes

--- MANUSCRIPT (Chinese submission manuscript v7, 矿业安全与环保) ---
"""

ROLE_HEAD = {
    "deepseek": """ROLE ASSIGNMENT: You are the ADVERSARIAL reviewer conducting the v7 Gate B \
re-review for 矿业安全与环保 (original adversarial role, re-reviewing the revised manuscript). Your \
primary job is to attack the v7 manuscript: try to refute its main claims, question the data and \
definitions (self-reported administrative records, DEGREE_INJURY_CD coding, UG_LOCATION_CD coding \
break in 2003-2004, the absence of a location-level work-hour denominator, severe share as a \
within-location composition rather than a rate, multiple testing and Bonferroni choice, 2005-2024 \
window choice, 2020 anomaly, compression to 6,000-8,000 字 and its possible loss of qualifiers), \
verify whether the v7 fixes for D-P1-1, K-P1-1, K-P1-2, D-P2-1, D-P2-2 and K-P2-2 are actually \
present and correct without introducing new errors or overclaims, identify any remaining fatal \
flaw, and test whether it now deserves publication in 矿业安全与环保. Be skeptical but fair; every \
objection must cite the manuscript text or numbers.\n\n""",
    "qwen": """ROLE ASSIGNMENT: You are the VERIFICATION reviewer (v7 Gate B re-review panel, original \
verification role). Your primary job is to audit internal coherence of v7: check Chinese and \
English abstract numbers against each other and against the text and Tables 1-4, arithmetic claims \
(percent changes, Wilson intervals, Katz 95% CIs of prevalence ratios, chi-square and Cramer's V, \
Bonferroni and Fisher adjusted p values, Poisson and log-linear trend estimates with CIs, 2005->2024 \
percentage changes, sensitivity scenario arithmetic S1-S8, sample/count consistency, reference \
numbering and self-citations), verify that the v7 fixes (D-P1-1 "在数值上" in the Chinese abstract, \
K-P1-1 six-main-location wording in 2.1 and 3.1, K-P1-2 Table 2 note with the 53 and 12 cases, \
D-P2-1 section 2.3 denominator and Caving small-count note, D-P2-2 Table 1 note mapping, K-P2-2 \
"relative annual rate" in the English abstract) are actually present, and whether the journal's \
requirements (6,000-8,000 字, title <=20 Chinese characters, abstract >=350 字, 6-8 keywords, 20+ \
bilingual references, 4 tables and 3 figures, word-like 7,995) are met or pending. Report any \
mismatch you can verify from the text; do not invent numbers.\n\n""",
    "zhipu": """ROLE ASSIGNMENT: You are the INDEPENDENT third-vendor reviewer (original independent \
third role) re-reviewing the revised v7 manuscript. Give a fresh, balanced assessment of the v7 \
study's contribution, validity, and fit to 矿业安全与环保, focusing on whether the \
location-by-severe-share analysis, the 2003-2004 coding-break detection and window restriction, the \
near-face concentration and intersection severe-share findings, the joint location-method- \
classification profile and the compression into the journal's 6,000-8,000 字 format are a genuine, \
non-trivial addition over the raw MSHA accident tables, whether the v7 fixes are adequate and \
whether the study meets the journal's scope and quality expectations for a Chinese mine-safety \
engineering readership.\n\n""",
    "seed": """ROLE ASSIGNMENT: You are the NEW-VENDOR independent reviewer (a model from a vendor \
that did not participate in the v6 Gate B initial review), reading the revised v7 manuscript \
fresh. Your primary job is an independent verification: (a) check whether the v7 changes correctly \
and consistently implement the adjudicated items (Chinese abstract "该差异在数值上主要见于煤矿"; six-main- \
location fatal-share wording in 2.1 and 3.1; Table 2 note covering only six main locations with \
coal 53 and metal/non-metal 12 cases; section 2.3 denominator including 3,332 missing and Caving \
240 small count; Table 1 note with eight-location Chinese mapping; English abstract relative \
annual rates), (b) independently verify that no P0 remains and that numbers, tables, references \
1-20 (with three 矿业安全与环保 self-citations [2]-[4]), author order and declarations were not \
altered by the revision, and (c) assess the overall contribution, evidence limits and fit to \
矿业安全与环保. Be concrete and cite manuscript text or numbers; do not invent literature or \
numbers.\n\n""",
}


def build():
    ms = open(MS, encoding="utf-8").read()
    ms_bytes = open(MS, "rb").read()
    print("manuscript", len(ms), "chars", len(ms_bytes), "bytes",
          "sha256", hashlib.sha256(ms_bytes).hexdigest())
    for role, head in ROLE_HEAD.items():
        prompt = head + COMMON + INSTRUCTIONS + ms
        out = os.path.join(OUT_DIR, "gateB_zh_v7_prompt_%s.txt" % role)
        open(out, "w", encoding="utf-8", newline="\n").write(prompt)
        print(role, "prompt chars", len(prompt), "bytes", len(prompt.encode("utf-8")),
              "sha256", hashlib.sha256(prompt.encode("utf-8")).hexdigest(), "->", out)


if __name__ == "__main__":
    build()
