# Pre-trained Language Models in Civil Aviation Safety — Research Data

Research data accompanying the systematic review **Pre-trained Language Models in Civil Aviation Safety: A Systematic Review of Applications, Technical Approaches, and Limitations** by Haofeng Wang, Xiangge Li, Mingyang Sun, and Xiuting Zhou, China Academy of Civil Aviation Science and Technology.

**Dataset version:** 1.2  
**Publication cutoff for included studies:** 8 September 2026 (inclusive)

## Overview

The dataset covers 123 independent studies represented by 125 reports. It includes 118 studies identified through database searching and five through backward citation searching. The review covers 68 journal articles and 55 conference papers. Each included study was assessed against ten quality criteria, yielding 1,230 author-team-confirmed ratings. The materials support the study-level classifications, descriptive statistics, and assessment findings in the associated manuscript.

## Files

| Material | Contents |
|---|---|
| [S1 — Study coding](S1/S1_codebook.md) | 123 study-level coding records, definitions, bibliographic mapping and indices linking reported counts to individual studies. |
| [S2 — Eligibility decisions](S2/S2_README.md) | 161 database full-text exclusions, two companion-report linkages, and 25 backward-citation candidate decisions (five included, 20 not included). |
| [S3 — Quality assessment](S3/S3_Quality_Assessment_Codebook.md) | 1,230 item-level ratings, supporting locators and rationales, the assessment checklist, study scores and descriptive sensitivity analyses. |
| [S4 — Inter-rater agreement](S4/README.md) | Sampling frame, independent ratings for 30 studies, agreement estimates for primary application context and model route, and Python code to reproduce the analysis. |
| [S5 — Search strategies](S5/README.md) | Search dates, fields, queries, filters and record counts for six databases, with the procedure for backward citation searching. |

Version 1.2 adds S5. All files in S1–S4 are unchanged from [version 1.1](https://github.com/lixiangge/PLM-Civil-Aviation-Safety-Review/releases/tag/v1.1).

Version 1.1 adds S4. The files in S1–S3 and the original study classifications are unchanged from [version 1.0](https://github.com/lixiangge/PLM-Civil-Aviation-Safety-Review/releases/tag/v1.0).

All CSV files use UTF-8 encoding and can be opened in spreadsheet software or imported into statistical software. Join the materials using `study_id`, which is a stable study identifier. In S2, `report_id` identifies a report and `representative_study_id` identifies its associated independent study. Use the S1 bibliographic mapping to resolve study IDs to cited works. Binary coding is not a direct measure of the quality of evidence. The QA ratings and descriptive scores are defined separately in the S3 codebook.

Blank bibliographic identifiers or URLs mean the value was not recorded in the source data; conditional fields are blank where inapplicable. These blanks are not unfinished entries. The QA code `NA` denotes a criterion that is not applicable; `U` denotes insufficient reporting or evidence to make a determination. All 1,230 ratings are complete.

## Citation

Wang, H.; Li, X.; Sun, M.; Zhou, X. *Pre-trained Language Models in Civil Aviation Safety: A Systematic Review of Applications, Technical Approaches, and Limitations — Research Data*, version 1.2 (2026). Cite the associated review when using its research findings. Machine-readable citation information is provided in [CITATION.cff](CITATION.cff).

## Source publications

These materials contain bibliographic references, author-prepared classifications, screening reasons, assessment rationales, and derived summaries. They do not redistribute source article PDFs, third-party database exports, or operational aviation datasets. Copyright and other rights in the underlying publications remain with their respective holders. See [NOTICE.md](NOTICE.md).
