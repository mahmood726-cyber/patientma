# Patient-important outcome terms in registered trials of four common cardiovascular conditions: a cross-sectional text analysis of ClinicalTrials.gov

**Article type:** Original research

**Authors:** Mahmood Ahmad [OWNER TO CONFIRM: full author list, order and corresponding author]

**Affiliations:** Royal Free Hospital, London, United Kingdom; Tahir Heart Institute, Rabwah, Pakistan [OWNER TO CONFIRM]

**ORCID:** [OWNER TO CONFIRM: the project records hold both 0000-0001-9107-3704 and 0009-0003-7781-4478]

**Keywords:** Outcome Assessment, Health Care; Patient Reported Outcome Measures; Cardiovascular Diseases; Heart Failure; Atrial Fibrillation; Hypertension; Coronary Disease; Clinical Trials as Topic; Registries

## Abstract

**Background:** Trials inform care best when they measure outcomes that matter to patients. We estimated how often the registered outcome titles of trials of coronary disease, heart failure, atrial fibrillation or flutter, and systemic hypertension contain terms for such outcomes.

**Methods:** Cross-sectional analysis of ClinicalTrials.gov records retrieved on 8 December 2026, not registered or prespecified. We included interventional studies, not withdrawn, with a registered condition matching one of the four. Primary and secondary outcome titles were searched with a list of patient-important and surrogate terms compiled without consensus methods. The search was compared with one AI system's reading of 100 random trials. No human coded any record, so neither the list nor the search is validated.

**Results:** Of 76,377 records, 16,835 trials were analysed. A listed patient-important term was detected in 7,231 (43.0%), including 2,983 (17.7%) among primary outcomes; 3,329 (19.8%) matched surrogate terms only and 6,275 (37.3%) neither. The share was 53.4% in heart failure, 51.5% in coronary disease, 48.1% in atrial fibrillation and 22.3% in hypertension. Against the AI reading, sensitivity was 71.9% (95% CI 59.2 to 81.9) and specificity 93.0% (81.4 to 97.6). Dropping six contestable concepts (post hoc) lowered the overall share to 34.9%. Quality of life, major adverse events, symptoms and medicine side effects were the concepts most often the only reason a trial was counted (post hoc).

**Conclusions:** Detected shares depend on which concepts are counted and how they are worded, and were lowest in hypertension. The AI reading suggests that the search misses registered concepts, but this is unvalidated and the figures are not lower bounds. They describe registry text, not adherence to a core outcome set, and need human coding before use as estimates.

## Introduction

Cardiovascular diseases are the leading cause of death worldwide [1]. A core outcome set is an agreed minimum list of outcomes to be measured and reported in all trials of a condition [2]. A systematic review found that uptake in randomised trials varied from 0% to 82% across the core outcome sets studied, and that it had been assessed for only 17 of 337 sets (5%) [3]. For cardiovascular conditions, the International Consortium for Health Outcomes Measurement has published standard sets for coronary artery disease [4], atrial fibrillation [5] and heart failure [6]; these were designed mainly to measure and compare care, not as core outcome sets for trials. In a review of 115 published percutaneous coronary intervention trials, 34 of 62 (55%) published after a core set became available used it [7]. A systematic review of 413 cardiovascular randomised trials published in 10 journals from 2005 to 2008 found that primary outcomes were patient important (death, morbidity or patient-reported outcomes) in 93 (23%) and that 65 (16%) used a patient-reported outcome measure [8]. In registered diabetes trials, patient-important outcomes were the primary outcome in 18% and a primary or secondary outcome in 46% [9]. The same consortium has also published a standard set for hypertension management in low- and middle-income countries [10].

We asked how often registered trials of four common cardiovascular conditions name at least one patient-important outcome, how often as a primary outcome, and how this differs by condition and trial characteristics. We did not measure adherence to any of the published sets [4-6]: the list used here is shorter or broader than those sets in places and was compiled by the author.

## Methods

### Design and reporting

Cross-sectional analysis of registry records, reported with reference to STROBE [11]. There was no registered protocol. The analysis was revised after an earlier exploratory version of this project had been run, and the rules below were therefore not prespecified.

### Data source

We used the ClinicalTrials.gov application programming interface, version 2.0.5 (data timestamp 8 December 2026). The registry has been described previously [12]. Records were retrieved with the condition query "cardiovascular" and then with the condition queries "heart failure", "coronary artery disease", "myocardial infarction", "acute coronary syndrome", "atrial fibrillation", "atrial flutter" and "hypertension". The second step was added because the single broad query missed eligible trials.

### Eligibility and denominator

We included interventional studies, excluding observational studies, expanded access records and studies withdrawn before enrolment. A study was eligible if the text of a registered condition matched heart failure, coronary disease (acute or chronic), atrial fibrillation or flutter, or systemic hypertension. Pulmonary, portal, ocular, intracranial and intra-abdominal hypertension were excluded. A trial could belong to more than one condition. Trials of other conditions were counted as not assessed, because no outcome list applies to them; they are not part of any denominator. Eligible trials with no registered outcome measure were excluded.

### Outcome terms

Table 1 gives the list. The list was compiled for an earlier exploratory version of this project and is used here unchanged [OWNER TO CONFIRM: who compiled it, and whether an AI system helped]; no consensus method was used. Titles of registered primary and secondary outcomes were converted to lower case, British spellings of selected words were harmonised, and terms were matched at the start of a word; short abbreviations had to match as whole words. Descriptions of outcome measures were not searched. A trial with more than one condition was matched against each applicable list. A trial with any patient-important match was counted as such even if it also matched surrogate terms. The term "AF burden" is in both atrial fibrillation lists and therefore counted as patient-important (29 trials were counted on that term alone). The coronary list has no term for cardiovascular death or stroke.

**Table 1. Outcome concepts and search terms**

| Condition | Patient-important concepts (terms) | Surrogate concepts (terms) |
|---|---|---|
| Heart failure | All-cause mortality (all-cause mortality, death from any cause, overall survival, total mortality); cardiovascular mortality (cardiovascular/cardiac/CV death or mortality); heart failure hospitalisation or worsening (heart failure hospitalization, HF hospitalization, HFH, worsening heart failure, urgent heart failure and variants); quality of life (quality of life, QoL, KCCQ, EQ-5D, EuroQol, MLHFQ, Minnesota Living); functional class (NYHA, functional class, functional capacity); 6-minute walk (6-minute walk, 6MWT, 6MWD); symptoms (symptom, dyspnea, breathlessness, fatigue, edema, patient-reported) | Ejection fraction (LVEF, ejection fraction); natriuretic peptides (NT-proBNP, BNP, natriuretic peptide); ventricular volumes and remodelling |
| Coronary disease | All-cause mortality (as above); myocardial infarction (myocardial infarction, MI, heart attack, reinfarction); major adverse events (MACE, major adverse cardiac or cardiovascular, composite endpoint, composite of death); quality of life (as above plus SAQ, Seattle Angina, SF-36); angina (angina, chest pain frequency); revascularisation (revascularization, PCI, CABG, percutaneous coronary, coronary artery bypass); stent thrombosis (stent thrombosis, ARC definite); major bleeding (major bleeding, TIMI major, BARC 3 or 5, ISTH major) | Troponin and cardiac biomarkers; angiographic measures (angiographic, stenosis, lesion, TIMI flow, late lumen loss) |
| Atrial fibrillation or flutter | Stroke or systemic embolism (stroke, systemic embolism, thromboembolic, cerebrovascular); all-cause mortality (as above); major bleeding (including intracranial bleeding); quality of life (quality of life, QoL, AFEQT, AF effect, EQ-5D, SF-36); symptoms (symptom, EHRA, palpitation, AF burden, patient-reported); recurrence (AF recurrence, freedom from AF, AF-free, rhythm control, sinus rhythm maintenance) | AF monitoring (AF burden, time in AF, AF episodes, Holter); left atrial size and remodelling |
| Systemic hypertension | All-cause mortality (as above); cardiovascular events (cardiovascular or CV event, myocardial infarction, stroke, MACE, heart failure, CV death); kidney outcomes (renal, kidney, eGFR decline, ESRD, dialysis, creatinine doubling, nephropathy); quality of life (quality of life, QoL, EQ-5D, SF-36, patient satisfaction); medicine side effects (side effect, adverse effect, tolerability, medication adherence, discontinuation) | Blood pressure (blood pressure, systolic, diastolic, mmHg); ambulatory blood pressure; arterial stiffness |

Table 1 is abridged; the term file and code supplied with the paper hold the exact strings.

### Outcomes and subgroups

The main measure was the proportion of trials with at least one listed patient-important concept in any primary or secondary outcome title. Secondary measures were the same proportion for primary outcomes only; the proportion with surrogate matches only; the proportion with no match; and the proportion naming a quality-of-life instrument. We described results by condition, phase, lead sponsor class, registry intervention type and start year. Because the data are an almost complete extract and not a random sample, we report counts and percentages without confidence intervals or hypothesis tests for these registry figures.

### Sensitivity analyses

We repeated the main measure (a) counting any mention of mortality, death or survival; (b) restricted to randomised treatment or prevention trials outside phase 1 and early phase 1; (c) assigning conditions from the registry's Medical Subject Headings terms; (d) restricted to records first posted by 1 April 2026; (e) restricted to records returned by the "cardiovascular" query; and (f) with the substring-matching code of the earlier exploratory version.

### Post hoc analyses

After the main results were known, we added: (a) a narrow list that drops NYHA or functional class, revascularisation, major adverse events or composite endpoints, atrial fibrillation recurrence, and, for hypertension, kidney outcomes and medicine side effects; (b) counts of uncounted trials whose titles held selected wordings absent from the list, using patterns that were not validated; (c) the sample check by condition; (d) for each concept, the number of trials matching it and the number counted only because of it; and (e) the number of hypertension trials counted only because of "stroke volume" or "stroke work", or renal wording that names a procedure or artery measure. The main analysis and term list were not changed. We did not extend the list to recover missed wordings, because the missed wordings were already known from the sample and any retest by the same kind of reader would not be independent.

### Sample check

An AI system (Claude) read the condition and outcome titles of 100 trials drawn at random (seed 20261208) and recorded, under a written rubric and without seeing the program's result, whether any outcome stated a listed concept in any wording. The sample was drawn from the analysed set as it stood before the condition rules were extended (16,237 trials), so it does not represent the trials added by the extension. The reader saw shortened titles first and full text for doubtful cases. We calculated sensitivity, specificity and predictive values of the term search against this reading, with Wilson 95% confidence intervals [13]. The same reader screened 100 not-assessed trials for missed eligible conditions. The first such sample (seed 20261209) showed missed wordings of coronary disease; the condition rules were extended and a new sample drawn (seed 20261210). This is not validation by a human assessor.

### Who coded what

All classification of the 16,835 trials was done by the program. All sample labels (100 analysed trials; 100 and 100 not-assessed trials) were made by one AI system (Claude, Anthropic; model version [OWNER TO CONFIRM]) working under a rubric written before the samples were viewed. No person coded, checked or adjudicated any record, so there is no second coder, no measure of agreement between coders, and no human reference standard. The AI system also helped to write the code and the text. A protocol, a stratified sample of 400 trials (100 per condition) and a blank sheet for two independent human coders are supplied with the data; they have not been used.

### Software

Python 3.13.13 (standard library for retrieval processing, matching and intervals) and matplotlib 3.10.9. No random numbers were used except to draw the check samples.

## Results

### Study flow

The queries returned 76,377 records, of which 16,835 trials entered the analysis (Figure 1); 1,314 of these came only from the condition-specific queries. A further 33,277 trials had none of the four conditions and were not assessed; the most frequent registered conditions among them included stroke, multiple myeloma, glaucoma and unspecified cardiovascular disease, reflecting the breadth of the registry's synonym matching. In all, 604 analysed trials had more than one of the four conditions.

![Flow diagram. 76,377 records, 52,041 interventional studies, 50,350 not withdrawn, 17,073 with one of four conditions, 16,835 analysed. 33,277 trials of other conditions are marked not assessed.](figures/figure1_flow.png)

**Figure 1. Study selection and denominator.** Trials of conditions without an outcome list are not assessed and are not counted as lacking an outcome.

### Outcomes by condition

At least one listed patient-important concept appeared in 7,231 trials (43.0%) and among primary outcomes in 2,983 (17.7%) (Table 2, Figure 2). A quality-of-life instrument or phrase appeared in 2,851 (16.9%). Hypertension differed from the other conditions: 54.6% of its trials matched surrogate terms only, mainly because blood pressure is the usual endpoint.

**Table 2. Registered outcomes by condition (number of trials and percentage)**

| Condition | Trials | Any listed patient-important | Listed patient-important as primary | Surrogate only | No match | Quality of life |
|---|---|---|---|---|---|---|
| Coronary disease | 6,019 | 3,097 (51.5) | 1,423 (23.6) | 344 (5.7) | 2,578 (42.8) | 743 (12.3) |
| Heart failure | 4,256 | 2,274 (53.4) | 887 (20.8) | 359 (8.4) | 1,623 (38.1) | 1,463 (34.4) |
| Atrial fibrillation or flutter | 2,474 | 1,190 (48.1) | 523 (21.1) | 101 (4.1) | 1,183 (47.8) | 479 (19.4) |
| Systemic hypertension | 4,739 | 1,057 (22.3) | 322 (6.8) | 2,587 (54.6) | 1,095 (23.1) | 352 (7.4) |
| All analysed trials | 16,835 | 7,231 (43.0) | 2,983 (17.7) | 3,329 (19.8) | 6,275 (37.3) | 2,851 (16.9) |

Condition rows overlap and do not add to the total.

![Stacked horizontal bars by condition showing the percentage with a listed patient-important outcome, surrogate only, and no match. Hypertension has 22 percent patient-important and 55 percent surrogate only; the other three conditions have about half with a patient-important outcome.](figures/figure2_by_condition.png)

**Figure 2. Registered outcome categories by condition.** Percentages of analysed trials. "No keyword match" means that the term search found neither list, not that the trial measured nothing of importance.

### Trial characteristics and time

Table 3 shows results by trial characteristics. These are unadjusted and confounded by condition and design. By start year, the overall share was 42.1% in 2000-2004, 40.4% in 2005-2009, 40.0% in 2010-2014, 42.1% in 2015-2019 and 46.1% from 2020. Within conditions the pattern was not uniform (Figure 3).

**Table 3. Listed patient-important outcomes by trial characteristics**

| Characteristic | Trials | Any (%) | As primary (%) |
|---|---|---|---|
| Phase 1 | 718 | 19.2 | 5.8 |
| Phase 2 | 1,327 | 38.1 | 13.9 |
| Phase 3 | 1,780 | 46.5 | 23.5 |
| Phase 4 | 2,755 | 45.2 | 21.1 |
| Phase not applicable | 9,590 | 44.1 | 17.3 |
| Sponsor: industry | 4,051 | 38.4 | 16.7 |
| Sponsor: "other" (mainly universities and hospitals) | 11,964 | 44.5 | 18.0 |
| Sponsor: other government | 496 | 45.0 | 18.1 |
| Sponsor: US federal or NIH | 213 | 33.8 | 20.2 |
| Intervention: drug | 6,399 | 38.9 | 17.5 |
| Intervention: device | 3,747 | 51.9 | 20.2 |
| Intervention: procedure | 1,990 | 51.9 | 23.6 |
| Intervention: behavioural | 2,255 | 41.4 | 14.9 |
| Intervention: dietary supplement | 478 | 19.0 | 5.2 |

Smaller categories (combined or early phases, other sponsor classes and other intervention types) are in the supplied results file. Intervention types overlap.

![Line chart of the percentage of trials with a listed outcome by study start period from 2000 for each of four conditions. Hypertension stays between about 16 and 25 percent; the other conditions lie between about 40 and 60 percent without a steady trend.](figures/figure3_by_period.png)

**Figure 3. Listed patient-important outcomes by start year and condition.** Trials starting before 2000 (n=111) and without a start date (n=17) are not shown. Records were registered, and may have been edited, at different times relative to their start.

### Sensitivity analyses

Restricting to randomised treatment or prevention trials raised the overall share to 49.4%; no other change of population or condition assignment moved it by more than about three percentage points (Table 4).

**Table 4. Sensitivity analyses: percentage with at least one listed patient-important outcome**

| Analysis | All (n) | Coronary | Heart failure | AF | Hypertension |
|---|---|---|---|---|---|
| Main analysis | 43.0 (16,835) | 51.5 | 53.4 | 48.1 | 22.3 |
| Primary outcomes only | 17.7 (16,835) | 23.6 | 20.8 | 21.1 | 6.8 |
| Any mention of death or survival counted | 45.6 (16,835) | 53.7 | 58.3 | 50.6 | 23.3 |
| Randomised treatment or prevention, not phase 1 | 49.4 (9,858) | 58.9 | 64.3 | 56.6 | 22.6 |
| Conditions from MeSH terms | 41.8 (15,991) | 50.2 | 52.0 | 48.5 | 22.6 |
| First posted by 1 April 2026 | 42.7 (15,965) | 51.2 | 53.0 | 48.0 | 22.1 |
| "Cardiovascular" query only | 42.6 (15,521) | 51.4 | 53.0 | 48.7 | 22.3 |
| Earlier substring code | 40.7 (18,545) | 50.5 | 52.3 | 46.7 | 21.5 |

AF, atrial fibrillation or flutter. The earlier code assigns one condition per trial and counts pulmonary and other non-systemic hypertension as hypertension, which explains its different denominator.

### Sample check

In the 100 sampled trials the assigned condition was judged correct in all. The AI reading and the term search agreed on 81 trials (Table 5). Missed outcomes were mostly synonyms (for example "MACCE", "target lesion failure"), deaths not described as "all-cause", all-cause readmission, generic adverse-event wording in hypertension, and other phrasing of function or quality of life. Among not-assessed trials, 4 of 100 had an eligible condition under the first rules; after extension, 2 of a new 100 did (95% CI 0.6 to 7.0), which would correspond to about 670 (95% CI about 180 to 2,330) eligible trials among the 33,277 not assessed if the sample were representative, and sampling uncertainty is large. If the sample is representative, the AI reading puts the share with a listed concept at 57% (95% CI 47 to 66), against 44% for the search on the same trials.

**Table 5. Term search against blinded AI reading, 100 trials (not human validation)**

| | AI reading: listed concept present | AI reading: absent | Total |
|---|---|---|---|
| Term search: present | 41 | 3 | 44 |
| Term search: absent | 16 | 40 | 56 |
| Total | 57 | 43 | 100 |

Sensitivity 71.9% (95% CI 59.2 to 81.9); specificity 93.0% (81.4 to 97.6); positive predictive value 93.2% (81.8 to 97.7); negative predictive value 71.4% (58.5 to 81.6).

### Post hoc analyses

The narrow list lowered the overall share from 43.0% to 34.9%, mostly in coronary disease and hypertension (Table 6). Of counted trials, 105 were counted only because a title mentioned percutaneous coronary intervention or bypass surgery, which may name the setting rather than an outcome. Among uncounted atrial fibrillation trials, 246 had a title with recurrence or freedom-from-arrhythmia wording that the list did not cover (for example, "recurrence of atrial fibrillation"), so the main atrial fibrillation figure is affected by word order as well as by synonyms. Among uncounted coronary trials, 47 mentioned cardiovascular death or stroke. Table 7 shows which concepts carry each condition's share. Quality of life alone accounted for 511 heart failure trials (12.0% of the condition's trials), and major adverse events, quality of life and revascularisation for 460, 291 and 139 coronary trials; in hypertension, medicine side effects (296 trials, 6.2%), quality of life (266, 5.6%) and kidney outcomes (171, 3.6%) accounted for most counted trials, whereas all-cause mortality alone accounted for 16 (0.3%). In atrial fibrillation, stroke or systemic embolism, quality of life and symptoms each accounted for 134 to 156 trials and recurrence for 101.

**Table 6. Post hoc: narrow list, and sensitivity against the AI reading by condition**

| Condition | Main list (%) | Narrow list (%) | Concepts found by search / by AI reading in sample | Sensitivity % (95% CI) |
|---|---|---|---|---|
| Coronary disease | 51.5 | 40.1 | 17 / 25 | 68.0 (48.4 to 82.8) |
| Heart failure | 53.4 | 50.8 | 16 / 22 | 72.7 (51.8 to 86.8) |
| Atrial fibrillation or flutter | 48.1 | 43.7 | 6 / 7 | 85.7 (48.7 to 97.4) |
| Systemic hypertension | 22.3 | 12.3 | 3 / 6 | 50.0 (18.8 to 81.2) |
| All analysed trials | 43.0 | 34.9 | 41 / 57 | 71.9 (59.2 to 81.9) |

"Concepts found by search" counts trials in which both the search and the AI reading found a listed concept. Condition rows overlap.

**Table 7. Post hoc: trials matching each listed concept, and trials counted only because of that concept**

| Condition (trials) | Concept | Matching, n (%) | Counted only on this concept, n (%) |
|---|---|---|---|
| Heart failure (4,256) | Quality of life | 1,452 (34.1) | 511 (12.0) |
| | NYHA functional class | 600 (14.1) | 94 (2.2) |
| | 6-minute walk distance | 571 (13.4) | 79 (1.9) |
| | Symptom burden | 559 (13.1) | 189 (4.4) |
| | All-cause mortality | 383 (9.0) | 69 (1.6) |
| | Heart failure hospitalisation | 352 (8.3) | 54 (1.3) |
| | Cardiovascular mortality | 274 (6.4) | 26 (0.6) |
| Coronary disease (6,019) | Myocardial infarction | 1,438 (23.9) | 179 (3.0) |
| | Major adverse events | 1,416 (23.5) | 460 (7.6) |
| | Revascularisation | 1,295 (21.5) | 139 (2.3) |
| | Quality of life | 719 (11.9) | 291 (4.8) |
| | Stent thrombosis | 608 (10.1) | 27 (0.4) |
| | Angina frequency | 485 (8.1) | 73 (1.2) |
| | All-cause mortality | 390 (6.5) | 51 (0.8) |
| | Major bleeding | 258 (4.3) | 25 (0.4) |
| Atrial fibrillation or flutter (2,474) | Stroke or systemic embolism | 483 (19.5) | 154 (6.2) |
| | Quality of life | 475 (19.2) | 156 (6.3) |
| | Symptom burden | 414 (16.7) | 134 (5.4) |
| | Atrial fibrillation recurrence | 202 (8.2) | 101 (4.1) |
| | Major bleeding | 195 (7.9) | 24 (1.0) |
| | All-cause mortality | 168 (6.8) | 14 (0.6) |
| Systemic hypertension (4,739) | Quality of life | 377 (8.0) | 266 (5.6) |
| | Medicine side effects | 366 (7.7) | 296 (6.2) |
| | Renal outcomes | 275 (5.8) | 171 (3.6) |
| | Cardiovascular events | 217 (4.6) | 71 (1.5) |
| | All-cause mortality | 62 (1.3) | 16 (0.3) |

"Counted only on this concept" means no other listed concept matched in the trial. Percentages are of the trials of the condition. Concept names follow the term file; "symptom burden" includes the term "AF burden" in atrial fibrillation. For trials with more than one condition, such a trial is counted under each condition whose list matched.

## Discussion

In registered trials of coronary disease, heart failure and atrial fibrillation, a term search detected a listed patient-important outcome in about half, and in about a fifth as a primary outcome. In hypertension trials the figures were about a fifth and 7%, with most trials naming blood pressure and related measures only. The share in each condition rests heavily on a few concepts that are open to challenge (Table 7): quality of life, major adverse events (a composite, often defined by the trial), symptoms and medicine side effects were the only reason many trials were counted, whereas all-cause mortality was the only reason for 0.3% to 1.6% of trials in any condition. The search missed more than a quarter of the trials in which the AI reading found a listed concept, which suggests that the shares under this list are underestimates; that reading has not been checked by a human. They are not strict lower bounds, since the search also counts some trials wrongly, and a narrower definition of importance gives lower figures. We do not apply a sample correction to the full data set: 100 trials are too few to estimate it by condition. The lower figure in hypertension persisted under the narrow list, but the sample cannot exclude that part of the difference between conditions comes from unequal detection.

Whether a trial should measure a patient-important outcome depends on its purpose. Phase 1, mechanistic, procedural-technique and short blood-pressure trials often cannot do so, and their lower shares are not evidence of poor design. The restriction to randomised treatment or prevention trials is closer to the question of effectiveness, and about half of those trials matched.

The results cannot be compared directly with studies of uptake of a specific core outcome set [3,7], which require all outcomes in the set and usually read full reports. The review of published trials [8] used a different sample, period and definition, so its figures should not be compared directly with ours. A study of adherence to the published cardiovascular sets [4-6] would need their domains and instruments to be coded by trained assessors.

### Limitations

First, the outcome list was compiled by the author without a consensus process or patient involvement. It is not a core outcome set, and it mixes outcomes of unequal importance; revascularisation, stent thrombosis, functional class and atrial fibrillation recurrence are counted alongside death and quality of life. A standard set for hypertension exists [10] but is aimed at low- and middle-income countries and at measuring care, and the list was not mapped to it or to the three other cited sets. A limited PubMed search on 10 December 2026 (titles with "core outcome set" together with hypertension) found no core outcome set for systemic hypertension in adults; the COMET database was not searched, so absence is not established. Second, term matching errs in both directions. Besides the missed wordings above, words such as "PCI", "renal" or "symptomatic" can match text that names a setting rather than an outcome. In a post hoc check, 14 hypertension trials were counted only because "stroke" matched "stroke volume" or "stroke work", and 22 only because "renal" or "kidney" matched wording such as renal denervation or renal artery measures. Third, there was a single coder and it was an AI system: the same kind of system helped to write the analysis, no human coded or checked any label, no second coder was available, and no inter-coder agreement can be reported. The accuracy figures are therefore agreement with one AI reader, not validity, and the sample (100 trials, 4 to 25 per condition) is too small for condition-specific conclusions. A protocol for two independent human coders on a fresh stratified sample is supplied but was not carried out. Fourth, we searched outcome titles only. Fifth, records are as they stood on the retrieval date; outcomes may have been changed after the trial began, and registered outcomes may differ from those reported. Sixth, trials registered only in other registries are absent. Seventh, subgroup contrasts are unadjusted, and the accuracy sample was drawn before the condition rules were extended, so it does not cover the 598 trials added by the extension. Finally, the analysis was not prespecified.

## Conclusions

In ClinicalTrials.gov records for four common cardiovascular conditions, automated matching of outcome titles detects a listed patient-important term in fewer than half of trials, and least often in hypertension. This is a statement about detected registry wording. The percentages should not be quoted as the proportion of trials that measure nothing of importance, and should be treated as provisional until human coding confirms them.

## Abbreviations

AF, atrial fibrillation; BNP, B-type natriuretic peptide; CABG, coronary artery bypass grafting; CI, confidence interval; HF, heart failure; MACE, major adverse cardiac or cardiovascular events; MACCE, major adverse cardiac and cerebrovascular events; MeSH, Medical Subject Headings; MI, myocardial infarction; NIH, National Institutes of Health; NYHA, New York Heart Association; PCI, percutaneous coronary intervention; QoL, quality of life; STROBE, Strengthening the Reporting of Observational Studies in Epidemiology. Instrument and criterion names in Table 1 (AFEQT, ARC, BARC, EHRA, EQ-5D, ISTH, KCCQ, MLHFQ, SAQ, SF-36, TIMI) are given as used in registry text.

## Declarations

**Author contributions (CRediT):** Mahmood Ahmad: conceptualisation, methodology, software, formal analysis, writing - original draft, writing - review and editing. [OWNER TO CONFIRM; add co-authors and roles]

**Funding:** [OWNER TO CONFIRM: funding source or statement that there was none]

**Competing interests:** The author is an editor of this journal (Synthēsis) [OWNER TO CONFIRM: exact role and journal name]. The author takes no part in editorial decisions about this manuscript, and it is to be handled by an independent editor of the journal [OWNER TO CONFIRM: name of handling editor, and that the author is not first or last author if the journal policy requires it]. No other competing interests are declared [OWNER TO CONFIRM].

**Ethics:** The study used public registry records with no individual participant data. [OWNER TO CONFIRM: that no ethics review was required under the author's institutional policy]

**Patient and public involvement:** None.

**Data availability:** The retrieved extracts (data/ctgov_cardiovascular.csv.gz and data/ctgov_condition_supplement.csv.gz), retrieval metadata, per-trial classifications, results files (including both post hoc files), the three AI-check samples and their labels, and the blank sheet and key for the planned human coding are supplied with the manuscript. The source records are public at ClinicalTrials.gov and may have changed since retrieval. [OWNER TO CONFIRM: public repository and DOI before publication]

**Code availability:** All retrieval, analysis, checking, sampling and figure scripts (Python 3.13) are supplied, with the unmodified earlier code used for sensitivity analysis (f). Re-running the analysis and post hoc scripts on the supplied extracts reproduces the registry figures in the tables (the order of some keys in the results file varies between runs). [OWNER TO CONFIRM: repository, licence and version tag]

**Use of AI:** An AI system (Claude, Anthropic) assisted with re-analysis, code, the sample check and revision of the text. [OWNER TO CONFIRM: the author has reviewed the work and takes responsibility for it]

## References

1. Roth GA, Mensah GA, Johnson CO, Addolorato G, Ammirati E, Baddour LM, et al. Global burden of cardiovascular diseases and risk factors, 1990-2019: update from the GBD 2019 study. J Am Coll Cardiol. 2020;76(25):2982-3021. doi:10.1016/j.jacc.2020.11.010. PMID: 33309175.
2. Williamson PR, Altman DG, Bagley H, Barnes KL, Blazeby JM, Brookes ST, et al. The COMET Handbook: version 1.0. Trials. 2017;18(Suppl 3):280. doi:10.1186/s13063-017-1978-4. PMID: 28681707.
3. Hughes KL, Clarke M, Williamson PR. A systematic review finds Core Outcome Set uptake varies widely across different areas of health. J Clin Epidemiol. 2021;129:114-123. doi:10.1016/j.jclinepi.2020.09.029. PMID: 32987162.
4. McNamara RL, Spatz ES, Kelley TA, Stowell CJ, Beltrame J, Heidenreich P, et al. Standardized outcome measurement for patients with coronary artery disease: consensus from the International Consortium for Health Outcomes Measurement (ICHOM). J Am Heart Assoc. 2015;4(5):e001767. doi:10.1161/JAHA.115.001767. PMID: 25991011.
5. Seligman WH, Das-Gupta Z, Jobi-Odeneye AO, Arbelo E, Banerjee A, Bollmann A, et al. Development of an international standard set of outcome measures for patients with atrial fibrillation: a report of the International Consortium for Health Outcomes Measurement (ICHOM) atrial fibrillation working group. Eur Heart J. 2020;41(10):1132-1140. doi:10.1093/eurheartj/ehz871. PMID: 31995195.
6. Burns DJP, Arora J, Okunade O, Beltrame JF, Bernardez-Pereira S, Crespo-Leiro MG, et al. International Consortium for Health Outcomes Measurement (ICHOM): standardized patient-centered outcomes measurement set for heart failure patients. JACC Heart Fail. 2020;8(3):212-222. doi:10.1016/j.jchf.2019.09.007. PMID: 31838032.
7. Duncan A, Shiely F. Analysis of core outcome set reporting in coronary intervention trials. Open Heart. 2024;11(1):e002581. doi:10.1136/openhrt-2023-002581. PMID: 38688715.
8. Rahimi K, Malhotra A, Banning AP, Jenkinson C. Outcome selection and role of patient reported outcomes in contemporary cardiovascular trials: systematic review. BMJ. 2010;341:c5707. doi:10.1136/bmj.c5707. PMID: 21041324.
9. Gandhi GY, Murad MH, Fujiyoshi A, Mullan RJ, Flynn DN, Elamin MB, et al. Patient-important outcomes in registered diabetes trials. JAMA. 2008;299(21):2543-2549. doi:10.1001/jama.299.21.2543. PMID: 18523223.
10. Zack R, Okunade O, Olson E, Salt M, Amodeo C, Anchala R, et al. Improving hypertension outcome measurement in low- and middle-income countries. Hypertension. 2019;73(5):990-997. doi:10.1161/HYPERTENSIONAHA.118.11916. PMID: 30929516.
11. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet. 2007;370(9596):1453-1457. doi:10.1016/S0140-6736(07)61602-X. PMID: 18064739.
12. Zarin DA, Tse T, Williams RJ, Califf RM, Ide NC. The ClinicalTrials.gov results database: update and key issues. N Engl J Med. 2011;364(9):852-860. doi:10.1056/NEJMsa1012065. PMID: 21366476.
13. Wilson EB. Probable inference, the law of succession, and statistical inference. J Am Stat Assoc. 1927;22(158):209-212. doi:10.1080/01621459.1927.10502953.
