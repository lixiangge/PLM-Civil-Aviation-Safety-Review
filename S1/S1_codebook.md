# S1. Study-level binary coding and definitions

The coding matrix contains one row per included independent study (123 rows). `study_id` is the stable identifier used throughout these research data. `bibtex_key` is the citation key in the revised manuscript bibliography; it is not the published reference number. `first_verified_publication_year` is the verified year of first online/early access/formal publication where available, otherwise the bibliographic year. The bibliographic year may differ from the temporal-analysis year. `publication_type`, `primary_context`, and `model_route` are single-valued categories; all other coded fields are binary. 1 means the criterion was coded as met; 0 means the criterion was not coded as met, including missing reporting or insufficient evidence. A zero is not proof that the activity was absent. A study is counted at most once for any one label. Percentages use 123 as the denominator; totals across overlapping task rows must not be summed.

## Primary application context (one per study)

| Value | Definition |
|---|---|
| Safety reports and accident/incident text analysis | Analysis of safety reports, accident or incident texts, including risk-related information extraction. |
| Human factors analysis and training support | Human factors knowledge, behavioral/cognitive analysis or specialized safety training. |
| ATC communication and operational semantics | Control communications, operational instructions and their semantic information. |
| Maintenance and airworthiness information | Maintenance faults, diagnosis and continuing airworthiness tasks. |
| Aeronautical information, regulations, and procedures | Aeronautical information, regulatory requirements, safety procedures and operational constraints. |

## Model route (one per study)

| Value | Definition |
|---|---|
| Encoder-based PLMs | The principal safety language task uses an encoder or semantic representation model for discrimination or representation. An LLM used only to construct/augment its training data does not make the route hybrid. Non-PLM CNN, clustering and graph algorithms do not constitute a hybrid PLM route. |
| Generative PLMs | The principal task uses a generative model (including T5, BART, GLM and generative LLMs). Routine embedding-based retrieval for generation does not establish a hybrid route. Synthetic safety reports as the main output with encoder classification used only for downstream evaluation are generative. |
| Hybrid approaches | Encoder/semantic representation and generative models both substantively perform and cooperate on the core safety task. Independent method comparisons do not constitute hybrid approaches; use the principal or recommended route and record the alternatives separately. |

## Task labels (multiple per study)

| Field | Definition |
|---|---|
| classification_risk_identification | Classification or risk identification as an actual task. |
| extraction_semantic_parsing | Information extraction or semantic parsing as an actual task. |
| topic_semantic_representation | Topic analysis or semantic representation as an actual task. |
| relation_network_analysis | Relation, factor association or network analysis as an actual task. |
| knowledge_graph_construction | The PLM contributes to graph extraction, construction or updating. Rule-based graphs made from structured data solely as external knowledge do not count. |
| retrieval_question_answering | Retrieval or question answering as an actual task. |
| generation_reasoning | Text generation (including summaries, reports or procedures) or semantic reasoning as an actual task. Augmentation of another model's training data alone does not count. |

## Adaptation and prompting (multiple per study)

| Field | Definition |
|---|---|
| domain_specific_pretraining | Explicit parameter training with a pre-training objective (e.g., MLM) on aviation corpora, including continued pre-training and pre-training from scratch. Supervised task fine-tuning alone is insufficient. When initialization is unclear, only the broader domain pre-training label is used. |
| full_parameter_finetuning | All parameters are explicitly reported as updated and the actual configuration supports this. Unspecified fine-tuning or conflicting configuration is insufficient. |
| parameter_efficient_finetuning | Explicitly implemented LoRA, adapter or other parameter-efficient adaptation with no unresolved conflicting training configuration. Proposals or citations alone do not count. |
| supervised_task_training | Training/fine-tuning with labeled or task input–output pairs. |
| data_augmentation | Explicit expansion, rewriting or generation of training data, or synthetic data as an evaluated research output. Ordinary random splitting or prompt examples alone do not count. |
| few_shot_training_adaptation | Explicit few-shot training or parameter adaptation with a small labeled sample; distinct from prompting. |
| zero_few_shot_prompting | Explicit inference with zero or a few in-context examples. General references to prompting do not suffice. |
| chain_of_thought_structured_reasoning | Explicit chain-of-thought or staged/structured reasoning procedures. Output formatting alone does not count. |
| domain_templates_output_constraints | Domain-specific prompt templates, taxonomies, predefined mappings, report templates, output constraints or rule checks guiding generation/reasoning. Ordinary supervised labels alone do not count. |

## External components and outputs (multiple per study)

| Field | Definition |
|---|---|
| retrieval_augmented_generation | Inference-time retrieval of task-relevant external knowledge (text, graph, structured database) used in generation or reasoning; includes dynamic SPARQL graph retrieval injected into prompts. Retrieving training examples only does not count. |
| knowledge_graph_output | The PLM contributes to graph extraction/construction/updating and the graph is a task output; not a graph made from external structured data solely to enhance generation. |
| knowledge_graph_enhancement | Graph knowledge supplies facts, constraints or relations during PLM processing. An output-only graph does not count; may overlap with RAG. |
| agent_multimodel_workflow | Agents or multiple substantive task components cooperate on the proposed safety task; ordinary single-model retrieval or independent baseline comparisons alone do not count. |

## Evaluation and validation (multiple per study)

| Field | Definition |
|---|---|
| dataset_evaluation | Task evaluation using data with reference labels or explicit evaluation criteria; ordinary internal holdout may count. |
| baseline_comparison | The proposed approach is compared with alternative/reference methods under comparable task conditions; unrelated numbers quoted from other papers do not suffice. |
| ablation | Controlled comparison with/without a component or factor, assessing its contribution; ranking different models is not necessarily ablation. |
| external_validation | Same task evaluated on an independent source, period or operational context separated from model training and prompt tuning. Ordinary random holdout, cross-validation, or unrelated data do not count. Unclear independence is coded conservatively. |
| expert_evaluation | Relevant domain professionals evaluate the actual model outputs for quality, correctness or safety relevance. Expert involvement in annotation alone is not enough. |
| case_evaluation | Empirical assessment of output effectiveness or limitations for specific safety cases/representative scenarios. Illustrative examples or demonstrations alone do not count. |
| near_operational_validation | Representative data collected in flight/ATC simulators, human-in-the-loop simulation, or end-to-end/replay testing preserving continuous operational sequences and key constraints. Prototype replay is weaker evidence. Ordinary historical-data splits, artificial utterances and hardware-performance tests do not automatically qualify. |
| operational_validation | Actual use in routine civil aviation work with reported performance or application outcomes. Offline historical data, simulation and replay do not qualify. |

## Coding decisions for borderline cases

N018279 is coded 0 for external validation because test independence is unclear. N018302 is coded 0 for both full-parameter and parameter-efficient fine-tuning because the update configuration is unspecified. N003925 meets the criteria for dataset evaluation, baseline comparison and ablation, but not near-operational validation: the evidence does not establish the fidelity of replay to a constrained continuous operational workflow. N013710 is generative rather than hybrid and does not meet the supervised task training criterion; N003727 is encoder-based rather than hybrid. N018004 and N003776 are not counted for baseline comparison because reference outputs or distinct task components are not alternative systems evaluated on the same task. External validation of N018430 concerns the semantic understanding component, not the entire pipeline; for N021578 it applies to specific ASR/prompt experiments rather than all Gemma experiments. N021572 is retained for its substantive Claude+RAG comparison; the performance of LISA is not attributed to generative PLMs. B119-00391 is encoder-based: T5 is a comparison model, while rules and RoBERTa form the principal workflow.

N017932 (TMCAS) is a co-authored study. M.S., who is not a co-author of TMCAS, conducted the initial screening and coding, followed by the sequential verification described in Sections 2.2 and 2.3. No external blinded reassessment was conducted. Section 6.3 and Supplementary Material S3 report the potential bias and the descriptive leave-one-out check. N017932 remains in the main synthesis.

The final matrix contains 118 studies selected through database searching and five added through backward citation searching. `S1_citation_index.csv` identifies studies for each label; `S1_cross_tabulation_index.csv` records the study IDs and counts underlying cross-tabulations. `reference_key_mapping.csv` connects study identifiers and citation keys to bibliographic records.

## Bibliographic linkage

`reference_key_mapping.csv` provides the revised manuscript reference number, citation key, bibliographic metadata, and available source URL for each study. The source URL is the DOI link when a DOI is recorded, otherwise the URL recorded in the manuscript bibliography. Blank DOI fields indicate that no DOI was recorded in the source bibliography; they do not imply that a DOI cannot exist. Study IDs and citation keys are retained for cross-file linkage. Empty study-ID lists in the indices correspond to zero counts.
