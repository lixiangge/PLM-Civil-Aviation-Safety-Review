# S5. Search strategies and backward citation searching

This file accompanies *Pre-trained Language Models in Civil Aviation Safety: A Systematic Review of Applications, Technical Approaches, and Limitations*. See [S2](../S2/S2_README.md) for the screening decisions.

[Web of Science Core Collection](#s51-web-of-science-core-collection) | [Scopus](#s52-scopus) | [TRID](#s53-trid) | [IEEE Xplore](#s54-ieee-xplore) | [ACM Digital Library](#s55-acm-digital-library) | [ACL Anthology](#s56-acl-anthology) | [Backward Citation Searching](#s57-backward-citation-searching)

The searches combined 47 NLP/PLM technology terms and 20 aviation terms, using OR within each block and AND between them. Safety relevance was assessed during screening rather than imposed as a third query block. Eligibility had no lower publication-year or language limit and used an inclusive publication cutoff of 8 September 2026. When the platform could not apply the precise cutoff, later records were removed from the exports. English-language queries in Scopus retrieved Chinese-language papers; one additional Chinese-language study was found through backward citation searching. No Chinese-language database was searched separately. The six databases yielded 35,474 records in 43 export files before deduplication. The expressions below reproduce the recorded search logic and field settings, with syntax reconstructed where necessary.

## S5.1 Web of Science Core Collection

The original search was conducted on 8 September 2026 and the supplementary search on 29 November 2026. The search field was Topic (TS), covering titles, abstracts, author keywords, and Keywords Plus. The original search used the Article document type; the document types covered across the searches were Article, Proceedings Paper, and Review Article. Review articles were retrieved but were not eligible for inclusion as original studies. The original and supplementary exports contained 3,722 and 2,052 records, respectively (5,774 in total after applying the publication cutoff). The search expression is given below.

```text
TS=(("natural language processing" OR NLP OR "text mining" OR "text analysis"
OR "text analytics" OR "text classification" OR "document classification"
OR "information extraction" OR "named entity recognition" OR NER
OR "relation extraction" OR "event extraction" OR "question answering"
OR "semantic analysis" OR "semantic understanding" OR "language understanding"
OR "machine reading comprehension" OR "language model*"
OR "pre-trained language model*" OR "pretrained language model*"
OR "large language model*" OR LLM* OR "foundation model*" OR Transformer*
OR "Transformer model*"
OR "Bidirectional Encoder Representations from Transformers" OR BERT OR RoBERTa
OR ALBERT OR DeBERTa OR ELECTRA OR DistilBERT OR XLNet
OR "Generative Pre-trained Transformer*" OR GPT OR "GPT-2" OR "GPT-3" OR "GPT-4"
OR ChatGPT OR "Text-to-Text Transfer Transformer" OR T5 OR BART OR LLaMA
OR "retrieval augmented generation" OR RAG OR "generative artificial intelligence"
OR "generative AI") AND (aviation OR aeronaut* OR aircraft OR airline*
OR "air transport*" OR "air transportation" OR "civil aviation"
OR "commercial aviation" OR "air traffic control" OR ATC
OR "air traffic management" OR ATM OR "air navigation service*" OR cockpit
OR pilot* OR "flight crew" OR "flight operation*" OR "aircraft maintenance"
OR "maintenance log*" OR "technical log*"))
```

## S5.2 Scopus

The search field was `TITLE-ABS-KEY` (titles, abstracts, and keywords). The original Article search on 8 September 2026 returned 6,020 records, and the Conference paper search on 28 November 2026 returned 5,717 records (11,737 in total after applying the publication cutoff). The main search expression is given below.

```text
TITLE-ABS-KEY(("natural language processing" OR NLP OR "text mining"
OR "text analysis" OR "text analytics" OR "text classification"
OR "document classification" OR "information extraction"
OR "named entity recognition" OR NER OR "relation extraction" OR "event extraction"
OR "question answering" OR "semantic analysis" OR "semantic understanding"
OR "language understanding" OR "machine reading comprehension" OR "language model*"
OR "pre-trained language model*" OR "pretrained language model*"
OR "large language model*" OR LLM* OR "foundation model*" OR Transformer*
OR "Transformer model*"
OR "Bidirectional Encoder Representations from Transformers" OR BERT OR RoBERTa
OR ALBERT OR DeBERTa OR ELECTRA OR DistilBERT OR XLNet
OR "Generative Pre-trained Transformer*" OR GPT OR "GPT-2" OR "GPT-3" OR "GPT-4"
OR ChatGPT OR "Text-to-Text Transfer Transformer" OR T5 OR BART OR LLaMA
OR "retrieval augmented generation" OR RAG OR "generative artificial intelligence"
OR "generative AI") AND (aviation OR aeronaut* OR aircraft OR airline*
OR "air transport*" OR "air transportation" OR "civil aviation"
OR "commercial aviation" OR "air traffic control" OR ATC
OR "air traffic management" OR ATM OR "air navigation service*" OR cockpit
OR pilot* OR "flight crew" OR "flight operation*" OR "aircraft maintenance"
OR "maintenance log*" OR "technical log*"))
```

## S5.3 TRID

The keyword search on 8 September 2026 covered indexed bibliographic and descriptive fields using the Articles and Papers result type. As the 650 retrieved records already covered both journal articles and conference papers, these results were retained for screening. Each of the four technology subgroups was combined with the complete aviation block using AND, and the four result sets were combined by union.

**Query 1.**

```text
("text analysis" OR "information extraction" OR "event extraction"
OR "language understanding" OR "language model*" OR LLM* OR RoBERTa OR DistilBERT
OR "Generative Pre-trained Transformer*" OR "GPT-3" OR T5 OR RAG) AND (aviation
OR aeronaut* OR aircraft OR airline* OR "air transport*" OR "air transportation"
OR "civil aviation" OR "commercial aviation" OR "air traffic control" OR ATC
OR "air traffic management" OR ATM OR "air navigation service*" OR cockpit
OR pilot* OR "flight crew" OR "flight operation*" OR "aircraft maintenance"
OR "maintenance log*" OR "technical log*")
```

**Query 2.**

```text
("natural language processing" OR "text analytics" OR "named entity recognition"
OR "question answering" OR "machine reading comprehension"
OR "pre-trained language model*" OR "foundation model*" OR ALBERT OR XLNet
OR "GPT-4" OR BART OR "generative artificial intelligence") AND (aviation
OR aeronaut* OR aircraft OR airline* OR "air transport*" OR "air transportation"
OR "civil aviation" OR "commercial aviation" OR "air traffic control" OR ATC
OR "air traffic management" OR ATM OR "air navigation service*" OR cockpit
OR pilot* OR "flight crew" OR "flight operation*" OR "aircraft maintenance"
OR "maintenance log*" OR "technical log*")
```

**Query 3.**

```text
(NLP OR "text classification" OR NER OR "semantic analysis"
OR "pretrained language model*" OR Transformer*
OR "Bidirectional Encoder Representations from Transformers" OR DeBERTa OR GPT
OR ChatGPT OR LLaMA OR "generative AI") AND (aviation OR aeronaut* OR aircraft
OR airline* OR "air transport*" OR "air transportation" OR "civil aviation"
OR "commercial aviation" OR "air traffic control" OR ATC
OR "air traffic management" OR ATM OR "air navigation service*" OR cockpit
OR pilot* OR "flight crew" OR "flight operation*" OR "aircraft maintenance"
OR "maintenance log*" OR "technical log*")
```

**Query 4.**

```text
("text mining" OR "document classification" OR "relation extraction"
OR "semantic understanding" OR "large language model*" OR "Transformer model*"
OR BERT OR ELECTRA OR "GPT-2" OR "Text-to-Text Transfer Transformer"
OR "retrieval augmented generation") AND (aviation OR aeronaut* OR aircraft
OR airline* OR "air transport*" OR "air transportation" OR "civil aviation"
OR "commercial aviation" OR "air traffic control" OR ATC
OR "air traffic management" OR ATM OR "air navigation service*" OR cockpit
OR pilot* OR "flight crew" OR "flight operation*" OR "aircraft maintenance"
OR "maintenance log*" OR "technical log*")
```

## S5.4 IEEE Xplore

The search was conducted on 28 November 2026 using the All Metadata field in Advanced Search/Command Search. To accommodate the platform's query-length limit, the technology block was divided into four subgroups and the aviation block into two subgroups. Each technology subgroup was paired with each aviation subgroup using AND, producing eight search expressions. The eight result sets were combined by union. Because IEEE Xplore limits the number of records per export, larger result sets were exported in multiple files. In total, 21 CSV files contained 14,044 records after applying the publication cutoff and before deduplication.

**Query 1.**

```text
("All Metadata":"text analysis" OR "All Metadata":"information extraction"
OR "All Metadata":"event extraction" OR "All Metadata":"language understanding"
OR "All Metadata":"language model*" OR "All Metadata":LLM*
OR "All Metadata":RoBERTa OR "All Metadata":DistilBERT
OR "All Metadata":"Generative Pre-trained Transformer*" OR "All Metadata":"GPT-3"
OR "All Metadata":T5 OR "All Metadata":RAG) AND ("All Metadata":aviation
OR "All Metadata":aeronaut* OR "All Metadata":aircraft OR "All Metadata":airline*
OR "All Metadata":"air transport*" OR "All Metadata":"air transportation"
OR "All Metadata":"civil aviation" OR "All Metadata":"commercial aviation"
OR "All Metadata":"air traffic control" OR "All Metadata":ATC)
```

**Query 2.**

```text
("All Metadata":"text analysis" OR "All Metadata":"information extraction"
OR "All Metadata":"event extraction" OR "All Metadata":"language understanding"
OR "All Metadata":"language model*" OR "All Metadata":LLM*
OR "All Metadata":RoBERTa OR "All Metadata":DistilBERT
OR "All Metadata":"Generative Pre-trained Transformer*" OR "All Metadata":"GPT-3"
OR "All Metadata":T5 OR "All Metadata":RAG)
AND ("All Metadata":"air traffic management" OR "All Metadata":ATM
OR "All Metadata":"air navigation service*" OR "All Metadata":cockpit
OR "All Metadata":pilot* OR "All Metadata":"flight crew"
OR "All Metadata":"flight operation*" OR "All Metadata":"aircraft maintenance"
OR "All Metadata":"maintenance log*" OR "All Metadata":"technical log*")
```

**Query 3.**

```text
("All Metadata":"natural language processing" OR "All Metadata":"text analytics"
OR "All Metadata":"named entity recognition" OR "All Metadata":"question answering"
OR "All Metadata":"machine reading comprehension"
OR "All Metadata":"pre-trained language model*"
OR "All Metadata":"foundation model*" OR "All Metadata":ALBERT
OR "All Metadata":XLNet OR "All Metadata":"GPT-4" OR "All Metadata":BART
OR "All Metadata":"generative artificial intelligence")
AND ("All Metadata":aviation OR "All Metadata":aeronaut* OR "All Metadata":aircraft
OR "All Metadata":airline* OR "All Metadata":"air transport*"
OR "All Metadata":"air transportation" OR "All Metadata":"civil aviation"
OR "All Metadata":"commercial aviation" OR "All Metadata":"air traffic control"
OR "All Metadata":ATC)
```

**Query 4.**

```text
("All Metadata":"natural language processing" OR "All Metadata":"text analytics"
OR "All Metadata":"named entity recognition" OR "All Metadata":"question answering"
OR "All Metadata":"machine reading comprehension"
OR "All Metadata":"pre-trained language model*"
OR "All Metadata":"foundation model*" OR "All Metadata":ALBERT
OR "All Metadata":XLNet OR "All Metadata":"GPT-4" OR "All Metadata":BART
OR "All Metadata":"generative artificial intelligence")
AND ("All Metadata":"air traffic management" OR "All Metadata":ATM
OR "All Metadata":"air navigation service*" OR "All Metadata":cockpit
OR "All Metadata":pilot* OR "All Metadata":"flight crew"
OR "All Metadata":"flight operation*" OR "All Metadata":"aircraft maintenance"
OR "All Metadata":"maintenance log*" OR "All Metadata":"technical log*")
```

**Query 5.**

```text
("All Metadata":NLP OR "All Metadata":"text classification" OR "All Metadata":NER
OR "All Metadata":"semantic analysis"
OR "All Metadata":"pretrained language model*" OR "All Metadata":Transformer*
OR "All Metadata":"Bidirectional Encoder Representations from Transformers"
OR "All Metadata":DeBERTa OR "All Metadata":GPT OR "All Metadata":ChatGPT
OR "All Metadata":LLaMA OR "All Metadata":"generative AI")
AND ("All Metadata":aviation OR "All Metadata":aeronaut* OR "All Metadata":aircraft
OR "All Metadata":airline* OR "All Metadata":"air transport*"
OR "All Metadata":"air transportation" OR "All Metadata":"civil aviation"
OR "All Metadata":"commercial aviation" OR "All Metadata":"air traffic control"
OR "All Metadata":ATC)
```

**Query 6.**

```text
("All Metadata":NLP OR "All Metadata":"text classification" OR "All Metadata":NER
OR "All Metadata":"semantic analysis"
OR "All Metadata":"pretrained language model*" OR "All Metadata":Transformer*
OR "All Metadata":"Bidirectional Encoder Representations from Transformers"
OR "All Metadata":DeBERTa OR "All Metadata":GPT OR "All Metadata":ChatGPT
OR "All Metadata":LLaMA OR "All Metadata":"generative AI")
AND ("All Metadata":"air traffic management" OR "All Metadata":ATM
OR "All Metadata":"air navigation service*" OR "All Metadata":cockpit
OR "All Metadata":pilot* OR "All Metadata":"flight crew"
OR "All Metadata":"flight operation*" OR "All Metadata":"aircraft maintenance"
OR "All Metadata":"maintenance log*" OR "All Metadata":"technical log*")
```

**Query 7.**

```text
("All Metadata":"text mining" OR "All Metadata":"document classification"
OR "All Metadata":"relation extraction" OR "All Metadata":"semantic understanding"
OR "All Metadata":"large language model*" OR "All Metadata":"Transformer model*"
OR "All Metadata":BERT OR "All Metadata":ELECTRA OR "All Metadata":"GPT-2"
OR "All Metadata":"Text-to-Text Transfer Transformer"
OR "All Metadata":"retrieval augmented generation") AND ("All Metadata":aviation
OR "All Metadata":aeronaut* OR "All Metadata":aircraft OR "All Metadata":airline*
OR "All Metadata":"air transport*" OR "All Metadata":"air transportation"
OR "All Metadata":"civil aviation" OR "All Metadata":"commercial aviation"
OR "All Metadata":"air traffic control" OR "All Metadata":ATC)
```

**Query 8.**

```text
("All Metadata":"text mining" OR "All Metadata":"document classification"
OR "All Metadata":"relation extraction" OR "All Metadata":"semantic understanding"
OR "All Metadata":"large language model*" OR "All Metadata":"Transformer model*"
OR "All Metadata":BERT OR "All Metadata":ELECTRA OR "All Metadata":"GPT-2"
OR "All Metadata":"Text-to-Text Transfer Transformer"
OR "All Metadata":"retrieval augmented generation")
AND ("All Metadata":"air traffic management" OR "All Metadata":ATM
OR "All Metadata":"air navigation service*" OR "All Metadata":cockpit
OR "All Metadata":pilot* OR "All Metadata":"flight crew"
OR "All Metadata":"flight operation*" OR "All Metadata":"aircraft maintenance"
OR "All Metadata":"maintenance log*" OR "All Metadata":"technical log*")
```

## S5.5 ACM Digital Library

The search was conducted on 29 November 2026 using Advanced Search. The recorded search plan specifies the ACM Full-Text Collection. Technology block T and aviation block A were each searched in Title, Abstract, and Author Keywords. Each of the three fields for T was paired with each of the three fields for A, yielding nine searches. Within each search the two blocks were combined by AND, and the final result set was the union of all nine combinations. The following blocks retain the recorded ACM syntax, including the split AND expressions for truncated phrases.

**Technology block (T).**

```text
"natural language processing" OR NLP OR "text mining" OR "text analysis"
OR "text analytics" OR "text classification" OR "document classification"
OR "information extraction" OR "named entity recognition" OR NER
OR "relation extraction" OR "event extraction" OR "question answering"
OR "semantic analysis" OR "semantic understanding" OR "language understanding"
OR "machine reading comprehension" OR (language AND model*)
OR ("pre-trained language" AND model*) OR ("pretrained language" AND model*)
OR ("large language" AND model*) OR LLM* OR (foundation AND model*) OR Transformer*
OR (Transformer AND model*)
OR "Bidirectional Encoder Representations from Transformers" OR BERT OR RoBERTa
OR ALBERT OR DeBERTa OR ELECTRA OR DistilBERT OR XLNet OR ("Generative Pre-trained"
AND Transformer*) OR GPT OR "GPT-2" OR "GPT-3" OR "GPT-4" OR ChatGPT
OR "Text-to-Text Transfer Transformer" OR T5 OR BART OR LLaMA
OR "retrieval augmented generation" OR RAG OR "generative artificial intelligence"
OR "generative AI"
```

**Aviation block (A).**

```text
aviation OR aeronaut* OR aircraft OR airline* OR (air AND transport*)
OR "air transportation" OR "civil aviation" OR "commercial aviation"
OR "air traffic control" OR ATC OR "air traffic management" OR ATM
OR ("air navigation" AND service*) OR cockpit OR pilot* OR "flight crew" OR (flight
AND operation*) OR "aircraft maintenance" OR (maintenance AND log*) OR (technical
AND log*)
```

The nine field combinations are given below in field notation. Each occurrence of T or A denotes the corresponding complete OR block above; for execution, expand the block in the indicated Advanced Search field. This notation describes the executed field combinations, rather than literal platform command strings.

```text
Q1 = (Title(T)) AND (Title(A))
Q2 = (Title(T)) AND (Abstract(A))
Q3 = (Title(T)) AND (Author Keywords(A))
Q4 = (Abstract(T)) AND (Title(A))
Q5 = (Abstract(T)) AND (Abstract(A))
Q6 = (Abstract(T)) AND (Author Keywords(A))
Q7 = (Author Keywords(T)) AND (Title(A))
Q8 = (Author Keywords(T)) AND (Abstract(A))
Q9 = (Author Keywords(T)) AND (Author Keywords(A))
Result = Q1 OR Q2 OR Q3 OR Q4 OR Q5 OR Q6 OR Q7 OR Q8 OR Q9
```

The search covered conference-related and journal records. The five BibTeX export files contained 3,025 records after date filtering: 2,591 conference-related records (2,537 individual conference-paper entries and 54 proceedings-volume entries) and 434 journal-article entries. Entire proceedings volumes were not eligible individual studies. The split AND expressions, such as `(air AND transport*)`, allow broader matching than an exact contiguous phrase.

## S5.6 ACL Anthology

The search was conducted on 29 November 2026. The full bibliography with abstracts provided by ACL Anthology (<https://aclanthology.org/anthology+abstracts.bib.gz>) was downloaded and searched locally. Titles and abstracts were searched using the technology and aviation blocks below.

**Technology block (T).**

```text
"natural language processing" OR NLP OR "text mining" OR "text analysis"
OR "text analytics" OR "text classification" OR "document classification"
OR "information extraction" OR "named entity recognition" OR NER
OR "relation extraction" OR "event extraction" OR "question answering"
OR "semantic analysis" OR "semantic understanding" OR "language understanding"
OR "machine reading comprehension" OR "language model*"
OR "pre-trained language model*" OR "pretrained language model*"
OR "large language model*" OR LLM* OR "foundation model*" OR Transformer*
OR "Transformer model*"
OR "Bidirectional Encoder Representations from Transformers" OR BERT OR RoBERTa
OR ALBERT OR DeBERTa OR ELECTRA OR DistilBERT OR XLNet
OR "Generative Pre-trained Transformer*" OR GPT OR "GPT-2" OR "GPT-3" OR "GPT-4"
OR ChatGPT OR "Text-to-Text Transfer Transformer" OR T5 OR BART OR LLaMA
OR "retrieval augmented generation" OR RAG OR "generative artificial intelligence"
OR "generative AI"
```

**Aviation block (A).**

```text
aviation OR aeronaut* OR aircraft OR airline* OR "air transport*"
OR "air transportation" OR "civil aviation" OR "commercial aviation"
OR "air traffic control" OR ATC OR "air traffic management" OR ATM
OR "air navigation service*" OR cockpit OR pilot* OR "flight crew"
OR "flight operation*" OR "aircraft maintenance" OR "maintenance log*"
OR "technical log*"
```

**Matching logic (pseudocode).**

```text
((MATCH(title, T) OR MATCH(abstract, T)) AND (MATCH(title, A)
OR MATCH(abstract, A)))
```

Here, `MATCH` indicates that at least one term in the specified block matches the field. The local script normalized each title and abstract separately using Unicode NFKC, lowercasing, removal of simple LaTeX formatting commands and braces, and tokenization into letter/digit strings. Hyphens and punctuation served as token boundaries. Phrases matched consecutive words, and an asterisk represented a prefix wildcard on the final token. The two blocks could match different fields; where an abstract was absent, only the title was searched.

The export scope included journal articles, conference papers, and records of uncertain publication type. Entries without titles and entries of type `book`, `proceedings`, `collection`, `string`, `comment`, and `preamble` were excluded. Records published in 2026 or later, or with uncertain publication years, were flagged for verification against the publication cutoff. The resulting export contained 244 records (242 conference-paper entries and two journal-article entries) after date filtering.

## S5.7 Backward Citation Searching

On 1 December 2026, reference lists of the 118 database-selected studies were searched. Title prescreening identified 354 candidate occurrences; 249 were repeated and 80 of the remaining 105 overlapped with the database results. Of the 25 distinct additional candidates, five were eligible after full-text reconsideration and 20 were not included. The final synthesis comprises 123 independent studies (125 reports).
