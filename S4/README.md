# Supplementary Material S4. Inter-rater agreement for two study classifications

*Pre-trained Language Models in Civil Aviation Safety: A Systematic Review of Applications, Technical Approaches, and Limitations*

## Scope

Section 2.3 reports a separate assessment of coding consistency. Two reviewers independently recoded the same 30 studies for primary application context and model route. The estimates compare the reviewers’ initial ratings. The original classifications in Table A1 were excluded from the agreement calculations. After reviewing the six discrepancies, we retained all original classifications. The exercise did not measure agreement on study selection, other coding fields or quality ratings.

| Variable | Agreement | Unweighted Cohen’s κ | 95% bootstrap CI |
|---|---:|---:|---:|
| Primary application context | 27/30 (90.0%) | 0.861 | 0.681–1.000 |
| Model route | 27/30 (90.0%) | 0.821 | 0.613–1.000 |

## Files and identifiers

- `S4a_sampling_frame.csv` lists all 123 independent studies in Table A1 order. The one-based row count excludes headers. The study identifiers match Table A1 and Supplementary Material S1. A blank sample identifier indicates a study outside the random sample.
- `S4b_paired_ratings.csv` contains one record for each sampled study, in draw order (C01 through C30). Suffixes A and B identify the two reviewers. Each reviewer assigned one label per variable. All 30 pairs are complete for both variables.
- `S4c_results.txt` reports agreement, expected agreement, κ, percentile confidence limits, contingency tables and the sample identifiers for discordant ratings.
- `S4d_reproduce.py` verifies the draw and recalculates the estimates from the two CSV files.

## Coding labels

The definitions follow Section 2.3 and Table A1. Each classification uses nominal categories.

| Variable | Label | Meaning |
|---|---|---|
| Context | Reports | Safety report and accident or incident text analysis |
| Context | Human factors | Human factors analysis and training support |
| Context | ATC | Air traffic control communication and operational semantic understanding |
| Context | Maintenance | Maintenance and airworthiness information processing |
| Context | Procedures | Aeronautical information, regulations and operational procedures |
| Route | Encoder | An encoder-based model performs the principal discrimination or representation task. |
| Route | Generative | A generative model produces the principal study output, which may include labels or structured fields. |
| Route | Hybrid | Encoder-based and generative models each make a substantive contribution to the same core task. |

## Review of discrepancies

The original codes retained in Table A1 are shown separately from the initial ratings used to estimate agreement.

| Sample | Study | Variable | Reviewer A | Reviewer B | Retained code |
|---|---|---|---|---|---|
| C03 | N015603 | Application context | Reports | ATC | ATC |
| C07 | N015850 | Model route | Generative | Hybrid | Hybrid |
| C15 | N002981 | Application context | Human factors | Reports | Reports |
| C17 | N005381 | Model route | Encoder | Hybrid | Encoder |
| C18 | N003033 | Model route | Generative | Encoder | Generative |
| C25 | N018215 | Application context | Reports | ATC | Reports |

## Reproduction

Extract all files together. In that directory, run `python S4d_reproduce.py`. The analysis used Python 3.12.16 and NumPy 2.3.5. The script writes the results to the console. No network access or original spreadsheets are required.

The draw used Python’s `random.Random(20261215).sample(frame, 30)` without replacement. The two variables were analyzed separately. For each contingency table, observed agreement is the diagonal total divided by 30. Expected agreement is the sum of the products of the corresponding marginal proportions. The unweighted estimate is κ = (observed − expected) / (1 − expected).

A separate NumPy generator, `np.random.default_rng(20261215)`, drew 100,000 bootstrap samples of 30 studies with replacement. Each selected study retained both reviewers’ ratings. The same resampled indices were used for both variables. The script recomputes the marginal proportions and κ within each resample. The 2.5th and 97.5th percentiles of the resulting distribution give the 95% confidence limits.
