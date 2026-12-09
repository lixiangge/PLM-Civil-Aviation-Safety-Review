# S3 Quality Assessment Codebook

**Assessment checklist, version 1.1**

## Assessment scope and provenance

The assessment unit is one of the 123 independent studies (118 identified through database searching and 5 through backward citation searching). Each study has one row per criterion. Use the representative full text and clearly identified companion material, when available. Judge the core civil-aviation safety task and the experiments that support its main claims. If material results differ across core tasks, record those differences and base the rating on their consequences. The source bibliography key identifies the cited study. The published page number can differ from the 1-based physical PDF page used in the evidence record.

The checklist was added during manuscript revision. It is a study-level assessment of reported methods and evidentiary support, informed by machine-learning and NLP reporting guidance. The scoring rules are equally weighted and apply across study designs. Keep the original S1 coding and study inclusion independent of ratings. Use the scores for descriptive synthesis. Operational safety, bias risk and comparative model performance require separate evidence.

## Rating codes

| Code | Meaning and handling |
|---|---|
| Y | Clear full-text support meets the material requirements of the criterion. Counts as 2. |
| P | Positive evidence establishes partial fulfillment, with a material gap or uncertainty. Counts as 1. |
| N | Explicit evidence establishes a consequential failure of the criterion. Counts as 0. |
| U | The relevant full-text sections were reviewed and provide insufficient evidence to determine fulfillment. Counts as 0 for the support lower bound and is reported separately. |
| NA | A documented design genuinely makes the criterion inapplicable. Allowed only for QA3, QA5 and QA6 under their stated conditions. Excluded from the applicable denominator. |

An omission can justify P if the reported design partially addresses the criterion, or U if the available information supports no determination. Unassessed evidence or unresolved review disagreements would not receive an aggregate score. All assessments in the released data are complete. Assess the contribution of a missing detail to the core finding. The S1 evaluation tags describe types of assessment and do not determine a QA code.

## Criteria and decision rules

### QA1. Research objectives and task definition

- **Y** identifies the civil aviation safety problem, model task, essential inputs and outputs, and intended setting.
- **P** gives an identifiable goal and task but leaves a material output, user, or setting unclear.
- **N** documents a mismatch between the stated goal and the actual task or main evaluation that undermines the conclusion.
- **U** applies if the full text does not make the core task or purpose discernible.

### QA2. Data provenance and sample description

- **Y** documents the sources, scale, selection or construction, and design-relevant characteristics of the core development and evaluation data. Describe scenario source, construction and counts for simulations or constructed cases when relevant. Private data may qualify.
- **P** supplies some data details but omits relevant selection, provenance, composition, augmentation or class information that limits interpretation. A complete sampling frame or distribution of every secondary variable is unnecessary.
- **N** documents a material mismatch or evident selection bias against the stated task or target population without adequate restriction of the conclusion.
- **U** applies if the reported data source and composition cannot be identified.

### QA3. Annotation and reference quality

- **Y** establishes a task-appropriate reference and credible quality control. Relevant references include standardized labels, documented manual coding or translation, operational rules, independent answers or evidence, explicit expert criteria, and suitable topic quality criteria. Assess the protocol in context without requiring multiple labelers or a kappa statistic for every design.
- **P** identifies a usable reference or quality activity with a consequential gap in creation, verification, evaluator expertise, scoring or adjudication.
- **N** establishes a materially inappropriate, erroneous or circular reference, such as using only the evaluated model's unverified answer as ground truth.
- **U** applies if the reference basis or any supporting evidence cannot be determined.
- **NA** applies to a genuinely descriptive design with no meaningful reference, topic assessment, expert judgment or output correctness claim. Unsupervised methods can have an applicable reference.

### QA4. Model and method specification

- **Y** supplies enough information about the identifiable central model, responsibilities, workflow, and result-determining settings to understand the study. This includes material prompt, retrieval and constraint details where used.
- **P** makes the central model and workflow identifiable but leaves consequential implementation or evaluation settings unclear.
- **N** documents a material conflict in the actual core method or a mismatch between the stated and implemented method that changes interpretation.
- **U** applies if the model or procedure cannot be determined.

Assess whether the method can be understood here. Assess the actual materials and conditions for reproduction under QA10.

### QA5. Test independence and leakage control

- **Y** establishes the key separation between the evaluation and development, training, prompt selection, or other adaptation. It reasonably addresses design-relevant risks such as repeated reports, event grouping, temporal information, shared synthetic seeds, and access to target answers. An external test or proof of the absence of every theoretical contamination route is unnecessary. Authorized retrieval of relevant domain knowledge is compatible with independence.
- **P** establishes some concrete independence, such as a holdout, temporal or source separation, or independent participants, but leaves an important causal relationship between development and test unclear. Name both the documented separation and the outstanding risk. For example, random assignment of participants alone leaves case overlap with system development unresolved.
- **N** documents inappropriate overlap or use of final test results for development while treating the results as independent evidence. A merely possible risk is insufficient.
- **U** applies where only a test label, point result, independent reference answer, or general evaluation description is available without concrete separation evidence. Independent reference generation informs QA3 but cannot by itself establish test independence.
- **NA** is limited to genuinely exploratory description with no meaningful separation or claim of independent effectiveness or generalization.

### QA6. Appropriateness of baselines and comparisons

- **Y** uses relevant comparators or experimental controls that answer the main comparative claim under comparable task, data, resource and evaluation conditions. Explain important differences. Within-study comparisons of training counts, ablations or perturbations can qualify.
- **P** includes relevant comparisons but key comparability or coverage of the claimed advantage remains incomplete.
- **N** documents an unfair or inappropriate comparison or an explicit superiority claim with a confirmed absence of a meaningful comparator.
- **U** applies if the existence or conditions of a relevant comparator cannot be established.
- **NA** is permissible for exploratory or single-system feasibility work with no relative performance claim or need for a method comparison. A human gold answer belongs under QA3/QA7 unless used to compare a method's performance.

### QA7. Suitability of evaluation metrics

- **Y** defines metrics or a qualitative protocol relevant to the core task and stated scope. Give design-relevant treatment to class imbalance, safety-critical omissions, structure, factual correctness or regulatory consistency when they matter to the claim.
- **P** reports relevant metrics with a material blind spot, such as semantic overlap used as sole evidence for factual correctness.
- **N** documents an absence of substantive evaluation despite a core effectiveness claim, or uses measures incapable of testing the central claim.
- **U** applies when relevant scoring or evaluation criteria cannot be determined.

### QA8. Results reporting and uncertainty

- **Y** reports key outcomes, denominators and adequate context. Provide applicable variability, run counts, intervals or substantive limits when inference depends on random sampling, repeated runs or performance differences. Fixed or qualitative designs require interpretable evidence suited to their design.
- **P** has interpretable main results with incomplete denominators, groups, variation or statistical support. Record conflicting reported values when the core outcome remains interpretable.
- **N** documents materially uninterpretable core results or a conflict that undermines the central reported result or comparison.
- **U** applies if the main outcome or the way it was obtained cannot be determined.

### QA9. Error analysis and applicability limits

- **Y** provides both targeted evidence or diagnosis of relevant errors, failures or limitations and a clear applicability boundary consistent with what was evaluated. Quantitative or qualitative analysis is acceptable.
- **P** provides one of the two dimensions, or discusses both with a material lack of specificity.
- **N** documents denial of important reported failures or a substantive safety assurance unsupported by the evaluated conditions. Read the full context, including named human checks, safeguards and responsibility boundaries.
- **U** applies when the full text provides insufficient concrete evidence on both dimensions.

### QA10. Reproducibility

- **Y** makes the core resources, access conditions, materially important parameters and evaluation steps sufficient for meaningful verification or feasible reconstruction. Public artifacts can complement the paper. Private inputs or commercial APIs can qualify with clear authorized access or credible substitutes and adequate materials.
- **P** provides partially traceable resources or steps with consequential access, configuration, data or procedure gaps.
- **N** documents a substantive error or conflict that prevents the reported core procedure from being meaningfully reproduced.
- **U** applies when meaningful resource, workflow and access information is essentially absent.

The criterion concerns available support for reproduction. Every secondary parameter and exact numerical replication are unnecessary. An uninspected link or unavailable supplement establishes neither actual availability nor a missing artifact.

## Effective ratings, scores and reporting

Use the human-confirmed rating in the final synthesis. The quality assessment was completed by M.S., X.L. and H.W. M.S. assessed the original 118 studies, X.L. reviewed the judgments against the reports, and H.W. supervised the assessment and was responsible for resolving any remaining disagreements. Disagreements were resolved through discussion, with referral to H.W. if necessary. The author team confirmed all 1180 ratings for the original studies and all 50 ratings for the five additional studies without changes. There are no unresolved assessment items in the final dataset. The co-authored TMCAS study (N017932, `li2026tmcas`) was initially assessed by M.S., who is not a TMCAS co-author, under the same criteria and sequential review procedure as the other studies. No external blinded reassessment was conducted. Its ten human-confirmed ratings remain unchanged.

For each completed study assessment, let `D = Y + P + N + U`, using counts of the applicable rating codes.

- Evidence-support lower bound `100 × (2Y + P) / (2D)`.
- Alternative upper scenario `100 × (2Y + P + 2U) / (2D)`.
- Score among known applicable items `100 × (2Y + P) / [2(Y + P + N)]`, blank when the denominator is zero.

Report the uncertainty scenarios alongside the lower bound. These scenarios represent alternative treatments of incomplete reporting. Predefined lower-bound intervals are [0,25), [25,50), [50,75), and [75,100]. They do not define quality grades. Item distributions use the full 123 studies as one denominator and Y+P+N+U as the completed applicable denominator. Report NA and U explicitly. Keep group and sensitivity descriptions separate from the main sample counts. There is no eligibility threshold, pooled model performance analysis, or operational safety certification.

## Evidence and review fields

For Y/P/N, record the actual report identifier, physical PDF page, section or figure/table, a brief locator or faithful paraphrase, and the specific rationale. For U, record the inspected pages and the information absent. For NA, cite the design evidence that establishes inapplicability. Record companion sources separately. Do not append a companion report as an extra study. The final data contain the confirmed rating, report locator and English rationale for each criterion. Report identifiers link to the bibliographic records in S1 and the companion-report records in S2. The physical PDF page numbers refer to the source versions examined, not necessarily the printed page numbering. Source PDFs are not redistributed.

## Human assessment and verification (8 December 2026)

The human reassessment of the original 118 studies was completed on 7 December 2026. The five additional studies (B119-00220, B119-00391, B119-00528, B119-01563 and B119-01785) were assessed using the unchanged v1.1 checklist, and the author team confirmed their 50 ratings on 8 December 2026. `S3_Quality_Assessment.csv` contains all 1230 confirmed ratings and their supporting rationales and evidence locators. The original rating codes and rationales are unchanged. The procedure involved sequential verification, not independent duplicate appraisal. Section 6.3 describes the potential bias arising from shared authorship and the remaining limitations. The descriptive leave-one-out check excluding N017932 is included in S3. External code, data and online supplementary materials were not comprehensively inspected or tested.

## Data files

- `S3_Quality_Assessment.csv`: ten item-level ratings, evidence locators and rationales for each independent study.
- `S3_study_scores.csv`: criterion-level ratings and evidence-support scores for each study.
- `S3_item_summary.csv`: overall item-level rating distributions.
- `S3_group_item_summary.csv` and `S3_group_score_summary.csv`: descriptive distributions by study group.
- `S3_key_validation_studies.csv` and `S3_validation_sensitivity.csv`: validation evidence and sensitivity subsets.
- `S3_TMCAS_leave_one_out.csv`: descriptive sensitivity analysis excluding the co-authored TMCAS study. The blank excluded-study identifier in the all-included row indicates that no study was excluded.
