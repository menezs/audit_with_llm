## 3.2.5 Final Data Composition
The resulting corpus, GigaVerbo-v2, comprises 372 million documents in the default subset, totaling approximately 834 GB and 318 billion tokens. The excluded subset contains an additional 2.9 million documents (7.8 GB, 3 billion tokens). Combined, the corpus provides 841.8 GB of Portuguese text spanning 320 billion tokens.

## 1 Overview
- 
• 
Large-scale Portuguese corpus. A 320B-token cleaned corpus with rich educational and toxicity annotations (GigaVerbo-v2), plus 9.3B synthetic tokens for domain coverage (GigaVerbo-v2 Synth). 
- 
• 
Annotation and filtering models. Educational, toxicity, and instruction-quality classifiers trained from new auxiliary datasets and released for community use. 
- 
•

## 1 Overview
In this work, we introduce Tucano 2, a new generation of open Portuguese LLMs that substantially extends our earlier efforts. We construct a large-scale, high-quality Portuguese corpus of approximately 320 billion tokens, enriched with educational and toxicity annotations and complemented by 9.3 billion synthetic tokens to mitigate domain gaps. To support data curation, we develop auxiliary datasets and train specialized annotation models for educational content, toxicity, and instruction quality.

## 3 Pretraining Data
In this work, we introduce GigaVerbo-v2, an updated and substantially improved version of the original corpus. The development of GigaVerbo-v2 was informed by recent advances in corpus construction methodology, particularly the emphasis on language-specific filtering, learned quality classifiers, and synthetic data augmentation. We first survey related efforts in Portuguese corpus construction to contextualize our approach, then detail the technical pipeline used to build GigaVerbo-v2.

## Dataset Statistics.
The generation process spanned 4 months (January–June 2025) using 16 NVIDIA A40 GPUs distributed across two nodes, leveraging the vLLM library (kang2025demystifyingsyntheticdatallm) as our inference engine. We estimate approximately 48,000 GPU hours were consumed, corresponding to approximately 14,400 kWh of energy, yielding a carbon footprint of 5.3 metric tons of CO2e (see Section 10). The final GigaVerbo-v2 Synth dataset comprises 11,237,546 samples totaling approximately 9.3 billion tokens.

## 2.2 Pretraining Corpus
Gigaverbo [Corrêa et al.,, 2024] is a recent large Portuguese corpus with more than 100M documents; it aggregates multiple Portuguese subsets from previously existing datasets and then further filters documents using a general-purpose quality classifier developed by Gigaverbo authors. The corpus was used in the train of the Tucano models, Portuguese LLMs up to 2.4B parameters trained from scratch.

## 7.4 Training Recipe
Throughout all stages, we maintain a Portuguese-dominant mixture (63% overall) and supplement with high-quality English educational content (FineWeb-Edu (penedo2024finewebdatasetsdecantingweb), FineMath), synthetic data (Cosmopedia-v2 (allal2024cosmopedia), GigaVerbo-v2 Synth), and reasoning-focused datasets (OpenScience, Big Reasoning Traces, Math Meta Reasoning Filtered). The total training volume is approximately 408 billion tokens, distributed across 195,000 optimization steps.

## C.2 Statistics
Table C.4 summarizes the size and token counts for the two subsets of GigaVerbo-v2. The default subset comprises the primary curated corpus used for pretraining, whereas the excluded subset contains documents filtered out due to high toxicity scores. Within the default subset, we distinguish between educational content (documents with edu_int_score 3) and general web text.

## 4.1 Training Procedure
- 
• 
Portuguese: 2,000,000 text samples (sourced from GigaVerbo-v2). 
- 
• 
English: 2,000,000 text samples (sourced from FineWeb Edu (penedo2024finewebdatasetsdecantingweb)). 
- 
• 
Code: 975,000 text samples, covering 36 programming languages (sourced from the Starcoder dataset (li2023starcodersourceyou)). 

The resulting tokenizer has a vocabulary size of 49,152 tokens and employs the Byte-Pair Encoding (BPE) algorithm, with SentencePiece normalization and boundary handling.

## Abstract
Following our previous works, we now extend our dataset, GigaVerbo-v2, to a new degree of quality and scale, while also introducing a new synthetic dataset, GigaVerbo-v2 Synth, aimed at filling missing gaps in GigaVerbo-v2, and two post-training datasets, GigaVerbo-v2 SFT and GigaVerbo-v2 Preferences, that allow Portuguese LLMs to be trained in domains like retrieval augmented generation, coding, tool use, chain-of-thought reasoning, and many other domains of interest.

## Stage 3 (1-sqrt Decay):
35,000 steps, 74B tokens. The learning rate is annealed from the peak value using a 1-sqrt decay schedule. We further increase Portuguese content to 75%: 36% web text (GigaVerbo-v2, education score 4) and 39% synthetic data (GigaVerbo-v2 Synth, repeated 3), complemented by 15% English reasoning traces and 10% English mathematical content. This final stage emphasizes the use of high-quality Portuguese data and reasoning capabilities.

## E.3 Baseline Comparison
| Model | Param. | Tokens | NPM | ARC | Calame | Global PIQA | HellaSwag | Lambada | 
| GigaVerbo-v2 (Edu) | 1.5B | 46B | 39.31 | 32.80 | 57.90 | 82.00 | 44.90 | 37.70 | 
| Curió-1.1b | 1.1B | 1.15T | 39.16 | 30.40 | 59.20 | 75.00 | 49.50 | 46.70 | 
| GigaVerbo-v2 (Edu+Synth) | 1.5B | 46B | 37.49 | 34.40 | 57.90 | 75.00 | 46.00 | 39.00 | 
| Curió-edu-1b1 | 1.1B | 1.02T | 34.77 | 32.20 | 54.90 | 69.00 | 46.30 | 42.90 | 
| GigaVerbo-v2 (Synth) | 1.5B | 46B | 33.86 | 32.60 | 56.10 | 72.00 | 43.90 | 33.90 |

## 2.1 Language Specialization
Tucano Corrêa et al., [2024] introduces models with up to 2.4 billion parameters, leveraging Gigaverbo, a mixture of datasets refined using custom classifiers. This work presents Curió 1.1B, a model trained on 120 billion unique tokens. Curió operates at a scale comparable to Tucano but is initialized from TinyLlama 1T [Zhang et al.,, 2024] rather than being trained from scratch.

## Stage 2 (Stable):
60,000 steps, 140B tokens. The learning rate remains stable at the peak value. The mixture becomes more diverse: 54% Portuguese web text (GigaVerbo-v2, education score 4, repeated 2), 14% Portuguese synthetic data (GigaVerbo-v2 Synth, repeated 2), 21% English synthetic data (Cosmopedia-v2), 10% English educational content (FineWeb-Edu), 8% reasoning traces (OpenScience, Big Reasoning Traces, Math Meta Reasoning), and 5% mathematical content (FineMath).

## 3.2 GigaVerbo-v2: Construction
With these insights in mind, our goals for GigaVerbo-v2 were to (1) increase the overall size of the corpus, (2) improve data quality through both heuristic and learned filtering, (3) augment the corpus with high-quality synthesized data, and (4) maintain full openness and reproducibility of the entire pipeline.

## 3.4 Data Ablation Study
Even with a much smaller compute budget (46B tokens) compared to other models (e.g., Curió seen 1 trillion tokens of pretraining and 150 billion tokens of continual pretraining, Llama-3.2-1B seen 9 trillion tokens of pretraining), the models trained on GigaVerbo-v2 and GigaVerbo-v2 Synth achieve competitive performance across all evaluated benchmarks (see Appendix E).

## 3.1.2 From HTML to Text
In the result section, we will discuss the impact of each processing step. Our final dataset comprises 125 billion Portuguese tokens, comparable to other major open-source Portuguese corpora, such as mC4 [Xue,, 2020] (160 billion tokens), ClueWeb22-A [Overwijk et al.,, 2022], which contains approximately 100 billion tokens, and Gigaverbo [Corrêa et al.,, 2024], which contains 130 billion unique tokens.

## 3.3 GigaVerbo-v2-Synth: Synthetic Augmentation
To complement our web-sourced corpus, we generated a synthetic dataset named GigaVerbo-v2 Synth, inspired by approaches such as Cosmopedia (allal2024cosmopedia). The goal was to generate high-quality, diverse text data to fill gaps in domains where web data are scarce or of low quality.

## L.3 GigaVerbo-v2 Preferences: Statistics
Table L.44 provides the full composition of the GigaVerbo-v2 Preferences dataset.

| Subset | Examples | Chosen Tok. | Rejected Tok. | Total Tok. | 
| Harmless (reasoning) | 9,641 | 6,105,673 | 4,571,353 | 10,677,026 | 
| Harmless (no reasoning) | 10,521 | 4,711,020 | 4,057,440 | 8,768,460 | 
| Harmful (reasoning) | 4,008 | 1,462,284 | 3,242,908 | 4,705,192 | 
| Harmful (no reasoning) | 4,267 | 809,240 | 2,795,035 | 3,604,275 | 
| Total | 28,437 | 14,278,217 | 13,666,736 | 27,945,053 |

## Stage 1 (Warmup+Stable):
100,000 steps, 292B tokens. The learning rate increases linearly over the first 2,000 steps to a peak, then remains constant for the remaining 98,000 steps. The data mixture comprises 61% Portuguese educational content (GigaVerbo-v2, education score 3, repeated 2) and 39% English content (30% FineWeb-Edu, 9% FineMath).

