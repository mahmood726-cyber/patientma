# Second-coder protocol: independent human validation of the outcome-term search

For the owner. Nothing in this file has been done yet. No human has coded any record of this study. The only
labels that exist (data/handcheck_ai_labels.json) were made by one AI system and are not validation.
This file is the plan and the sheet needed to close the one open blocker in REVIEW.md. It is not part of the manuscript.

## What exists now (do not overstate it)

| Item | Who did it | Status |
|---|---|---|
| Outcome term list (code/original/shared/comet_outcomes.json) | Written for an earlier exploratory version of the project; owner to state who compiled it and whether AI helped | no consensus process, no patient input |
| Condition rules and word-boundary matching | Author with AI assistance | disclosed in the paper |
| Sample A labels (100 analysed trials) | One AI system (Claude) | single reader, no human check, not blinded to the rubric it was given |
| Samples B (not-assessed, 100 + 100) | The same AI system | single reader |
| Human coding | nobody | **missing** |

## What the human coders will do

Two people who did not write the term list, working separately, without seeing each other's answers or the matcher's result.
Ideally one clinician (cardiology) and one methodologist. Neither should be the owner or the AI.

Files:
- `data/second_coder_sheet_blank.csv` is the sheet. Each coder works on **their own copy** and fills only their own columns
  (`coder1_...` or `coder2_...`). 400 trials: 100 per condition (coronary disease, heart failure, atrial fibrillation or flutter,
  hypertension), each with exactly one of the four conditions, drawn at random (seed 20261211) from the analysed set after
  removing the 100 trials of sample A. Regenerate with `python code/draw_second_coder.py` (identical output expected).
- `data/second_coder_key.csv` holds what the matcher decided. **Do not give it to the coders.** Open it only after both sheets are locked.

### Per trial, each coder records

1. `condition_ok_0_1`: 1 if a registered condition really is the assigned condition (heart failure; coronary disease, acute or
   chronic; atrial fibrillation or flutter; systemic hypertension; not pulmonary, portal, ocular, intracranial or intra-abdominal
   hypertension).
2. `concept_present_0_1`: 1 if any primary or secondary outcome title states a concept on the list for the assigned condition,
   however worded (list below). Read titles only, as the matcher does. Do not infer from the trial's purpose.
3. `concepts_found_list`: the concepts you counted, separated by semicolons.
4. `counted_only_on_setting_0_1`: 1 if the only reason you said yes is wording that names the setting or procedure rather than
   an outcome (for example "30 days after PCI", "patients undergoing CABG"); 0 otherwise. This answers REVIEW.md major comment 5.
5. `notes`: anything unclear, in a few words.

### Concept list (the list under test; do not add to it)

- Heart failure: all-cause death; cardiovascular death; heart failure hospitalisation or worsening; quality of life or health
  status instrument; NYHA class or functional capacity; 6-minute walk; symptoms (dyspnoea, fatigue, oedema, patient-reported).
- Coronary disease: all-cause death; myocardial infarction; major adverse cardiac events or a composite including death or
  infarction; quality of life; angina; revascularisation; stent thrombosis; major bleeding.
- Atrial fibrillation or flutter: stroke or systemic embolism; all-cause death; major bleeding; quality of life; symptoms;
  recurrence of or freedom from atrial fibrillation.
- Hypertension: all-cause death; cardiovascular events (infarction, stroke, heart failure, cardiovascular death, MACE);
  kidney clinical outcomes or function; quality of life or satisfaction; side effects, tolerability, adherence or discontinuation.

Rules: "mortality" or "death" without "all-cause" counts as all-cause death. Blood tests, imaging, blood pressure, haemodynamics
and procedure times do not count. A generic "adverse events" outcome counts for hypertension (side effects) only. Surrogate-only
trials score 0. Doubtful wording: score what the words say and note it; do not guess intent.

## Procedure

1. Both coders read this file and code rows 381 to 400 together as practice. Those 20 rows are then **discarded from the
   analysis** (the analysed sample is rows 1 to 380, about 95 per condition). If the practice shows the rules need changing, write
   the change down with the date before coding the rest and report it.
2. Code rows 1 to 380 independently. Record the time taken per 100 rows.
3. Lock both sheets (save read-only, record a checksum). Only then compute agreement and open the key.
4. Resolve every disagreement by discussion; a third person (not the owner) decides if they cannot agree. Record the consensus in
   `consensus_concept_present_0_1`. Keep the original two columns untouched.

## Analysis to prespecify before the key is opened

- Inter-coder agreement on `concept_present_0_1`: percent agreement and Cohen's kappa with 95% confidence interval, overall and by condition.
- Against the consensus: matcher sensitivity, specificity, positive and negative predictive value, with Wilson 95% intervals, overall and
  by condition (about 95 per condition gives an interval of roughly plus or minus 10 points for a proportion near 50%, wider for
  sensitivity because only the trials with the concept contribute).
- Share of trials with a listed concept by the consensus (the number the paper currently estimates at 57% from the AI reading), with
  a stratified estimate for the full analysed set weighting each condition by its size (hypertension 4,739; coronary 6,019;
  heart failure 4,256; atrial fibrillation 2,474; trials with more than one condition are excluded from the sample frame, which must be stated).
- Proportion of positives with `counted_only_on_setting` = 1.
- `condition_ok` rate.

## Rules that keep this honest

- Freeze the term list before opening the key. If the list is revised afterwards, the 400 coded trials are a development sample;
  report them as such and validate the revised list on a **new** random draw (change the seed, document it).
- Do not let the AI that helped to write the code label these trials or inspect the key before the coders have finished.
- Report both coders' roles, qualifications and any conflict of interest in the paper. Add them to Declarations as named authors or acknowledged contributors, as appropriate [OWNER TO CONFIRM].
- Report all results, including those that make the matcher look worse.
- Optional extra (not drawn): a second sheet of 100 not-assessed trials, to estimate the share with a missed eligible condition by human coding.

## After coding: what changes in the manuscript

Replace Table 5 and Table 6 with the human-coded versions (keep the AI check as a secondary comparison), rewrite the Abstract methods
and conclusions, and delete the "no human has validated" limitation only if the human results are in. Until then the paper must
keep describing the figures as unvalidated registry-text matches.
