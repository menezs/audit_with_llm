## 1 Overview
In this work, we introduce Tucano 2, a new generation of open Portuguese LLMs that substantially extends our earlier efforts. We construct a large-scale, high-quality Portuguese corpus of approximately 320 billion tokens, enriched with educational and toxicity annotations and complemented by 9.3 billion synthetic tokens to mitigate domain gaps. To support data curation, we develop auxiliary datasets and train specialized annotation models for educational content, toxicity, and instruction quality.

## Quality filtering.
Since GigaVerbo-v2 SFT is entirely LLM-generated, we implemented a dedicated quality filtering pipeline. We first annotated 500K randomly sampled interactions using an LLM-as-a-judge prompt (Qwen2.5-32B-Instruct scoring instruction adherence on a 1–5 scale) (see Section A), then fine-tuned Qwen3-4B-Base into a regression-based quality classifier, achieving F1-macro of 0.80 (F1 of 0.98 at the 3 acceptability threshold) (see Section K for details on the training o these annotators).

## 1 Overview
- 
• 
Large-scale Portuguese corpus. A 320B-token cleaned corpus with rich educational and toxicity annotations (GigaVerbo-v2), plus 9.3B synthetic tokens for domain coverage (GigaVerbo-v2 Synth). 
- 
• 
Annotation and filtering models. Educational, toxicity, and instruction-quality classifiers trained from new auxiliary datasets and released for community use. 
- 
•

## 11 Conclusion
In this work, we presented Tucano 2, a fully open suite of Portuguese large language models spanning 0.5B to 3.5B parameters, accompanied by the complete stack of artifacts required for reproducible development: large-scale pretraining corpora (GigaVerbo-v2, GigaVerbo-v2 Synth), annotation and filtering models, supervised fine-tuning and preference datasets (GigaVerbo-v2 SFT, GigaVerbo-v2 Preferences), a Portuguese evaluation suite, and all training recipes and code—released under permissive licenses.

## E.3 Baseline Comparison
| Tucano-2b4 | 2.4B | 500B | 33.55 | 30.40 | 50.30 | 73.00 | 48.80 | 32.40 | 
| Tucano-1b1 | 1.1B | 250B | 29.12 | 30.10 | 48.90 | 68.00 | 44.10 | 28.40 | 
| Llama-3.2-1B (9T) | 1.0B | 9T | 28.32 | 31.70 | 50.00 | 55.00 | 45.30 | 45.60 | 
| GigaVerbo-v2 (Non-Edu) | 1.5B | 46B | 28.05 | 25.60 | 56.50 | 65.00 | 38.30 | 35.20 | 
| GlorIA-1.3B (35B) | 1.3B | 35B | 27.27 | 26.40 | 54.70 | 64.00 | 36.40 | 36.70 | 
| Carvalho_pt-gl-1.3B | 1.3B | 31B | 26.75 | 27.00 | 53.40 | 63.00 | 38.50 | 33.60 |

## 2.2 Pretraining Corpus
Gigaverbo [Corrêa et al.,, 2024] is a recent large Portuguese corpus with more than 100M documents; it aggregates multiple Portuguese subsets from previously existing datasets and then further filters documents using a general-purpose quality classifier developed by Gigaverbo authors. The corpus was used in the train of the Tucano models, Portuguese LLMs up to 2.4B parameters trained from scratch.

## 3.2.4 Quality Annotation via LLM Judges
We employ Qwen/Qwen2.5-32B-Instruct (qwen2025qwen25technicalreport) as an LLM judge to annotate document quality. This model was selected for its strong multilingual performance, support for the Portuguese language, and a permissive Apache-2.0 license, which enables open redistribution of the resulting annotations.

## 2.1 Language Specialization
Tucano Corrêa et al., [2024] introduces models with up to 2.4 billion parameters, leveraging Gigaverbo, a mixture of datasets refined using custom classifiers. This work presents Curió 1.1B, a model trained on 120 billion unique tokens. Curió operates at a scale comparable to Tucano but is initialized from TinyLlama 1T [Zhang et al.,, 2024] rather than being trained from scratch.

## Appendix K Instruct-Completion Quality Annotators: Details
To filter GigaVerbo-v2 SFT at scale, we fine-tuned Qwen3-4B into two quality-assessment models from 500K LLM-annotated interactions.

## 4.4 Training from Scratch x Continued Pretraining
Figure 6 illustrates the NPM during our from-scratch training. The gains are generally increasing but show high variance. Notably, around the 200 billion tokens mark, approaching the end of the two epochs, some checkpoints demonstrate performance comparable to Tucano 1.1B, a recent Portuguese LLM trained from scratch on 250 billion tokens using the Gigaverbo dataset.

## 9.4.1 Instruct Variants
However, Tucano2 models lag behind on Instruction Following (IFEval-PT) and Coding (HumanEval), where models such as Qwen3-4B (79.33 IF, 86.59 Code) maintain clear advantages. This gap reflects limitations in our data mixture. For instance, GigaVerbo-v2 SFT does not contain samples designed to ”benchmax” IFEval-style prompts, and has a limited volume of coding-specific training samples (4%).

## Abstract
Following our previous works, we now extend our dataset, GigaVerbo-v2, to a new degree of quality and scale, while also introducing a new synthetic dataset, GigaVerbo-v2 Synth, aimed at filling missing gaps in GigaVerbo-v2, and two post-training datasets, GigaVerbo-v2 SFT and GigaVerbo-v2 Preferences, that allow Portuguese LLMs to be trained in domains like retrieval augmented generation, coding, tool use, chain-of-thought reasoning, and many other domains of interest.

## 4.2 Evaluation Results
| Model | Tokens | Vocab Size | SF | PCW | Chars/Token | 
| Tucano2-0.6B-Base | 906,049 | 49,152 | 1.51 | 0.56 | 2.88 | 
| GlorIA-1.3B | 950,349 | 50,258 | 1.58 | 0.47 | 3.04 | 
| Llama-3.2-1B | 1,147,831 | 128,256 | 1.91 | 0.61 | 2.72 | 
| SmolLM3-3B-Base | 1,147,831 | 128,256 | 1.91 | 0.61 | 2.72 | 
| OLMo-2-0425-1B | 1,150,948 | 100,278 | 1.92 | 0.61 | 2.71 | 
| Qwen3-0.6B | 1,155,951 | 151,669 | 1.93 | 0.61 | 2.68 | 
| Curió-1.1b | 1,304,472 | 32,000 | 2.17 | 0.55 | 3.09 |

## 3 Pretraining Data
In this work, we introduce GigaVerbo-v2, an updated and substantially improved version of the original corpus. The development of GigaVerbo-v2 was informed by recent advances in corpus construction methodology, particularly the emphasis on language-specific filtering, learned quality classifiers, and synthetic data augmentation. We first survey related efforts in Portuguese corpus construction to contextualize our approach, then detail the technical pipeline used to build GigaVerbo-v2.

## F.3 Computational Cost Analysis
| Tokenizer | SF | Vocab Size | Est. Compute (FLOPs) | 
| Tucano2-0.6B-Base | 1.51 | 49,152 | 7.2610 21 | 
| GlorIA-1.3B | 1.58 | 50,258 | 7.6210 21 | 
| Llama-3.2-1B | 1.91 | 128,256 | 9.8910 21 | 
| SmolLM3-3B-Base | 1.91 | 128,256 | 9.8910 21 | 
| OLMo-2-0425-1B | 1.92 | 100,278 | 9.6710 21 | 
| Qwen3-0.6B | 1.93 | 151,669 | 1.0210 22 | 
| Curió-1.1b | 2.17 | 32,000 | 1.0310 22 | 
| granite-3.3-2b-base | 2.29 | 49,152 | 1.1010 22 |

## F.2 Evaluation on Mixed-Language Text
| Model | Vocab Size | SF | PCW | Chars/Token | 
| Tucano2-0.6B-Base | 49,152 | 1.48 | 0.48 | 2.94 | 
| Llama-3.2-1B | 128,256 | 1.59 | 0.45 | 3.09 | 
| SmolLM3-3B-Base | 128,256 | 1.59 | 0.45 | 3.09 | 
| OLMo-2-0425-1B | 100,278 | 1.59 | 0.45 | 3.08 | 
| Qwen3-0.6B | 151,669 | 1.60 | 0.46 | 3.05 | 
| Curió-1.1b | 32,000 | 1.84 | 0.40 | 3.57 | 
| GlorIA-1.3B | 50,258 | 1.87 | 0.53 | 2.73 | 
| granite-3.3-2b-base | 49,152 | 1.91 | 0.48 | 2.86 |

## 1 Overview
Diverse SFT data. A large supervised fine-tuning collection spanning coding, tool calling, structured output, reasoning, and mathematics (GigaVerbo-v2 SFT). 
- 
• 
Dual-reasoning preference dataset. A new resource for preference optimization that captures complementary aspects of reasoning quality (GigaVerbo-v2 Preferences). 
- 
• 
Tucano 2 model family. Open Portuguese foundation models from 0.5B–3.5B parameters that outperform most prior Portuguese models of similar size (Tucano 2). 
- 
•

## 3.2 GigaVerbo-v2: Construction
With these insights in mind, our goals for GigaVerbo-v2 were to (1) increase the overall size of the corpus, (2) improve data quality through both heuristic and learned filtering, (3) augment the corpus with high-quality synthesized data, and (4) maintain full openness and reproducibility of the entire pipeline.

## 7.4 Training Recipe
Throughout all stages, we maintain a Portuguese-dominant mixture (63% overall) and supplement with high-quality English educational content (FineWeb-Edu (penedo2024finewebdatasetsdecantingweb), FineMath), synthetic data (Cosmopedia-v2 (allal2024cosmopedia), GigaVerbo-v2 Synth), and reasoning-focused datasets (OpenScience, Big Reasoning Traces, Math Meta Reasoning Filtered). The total training volume is approximately 408 billion tokens, distributed across 195,000 optimization steps.

## E.3 Baseline Comparison
| Model | Param. | Tokens | NPM | ARC | Calame | Global PIQA | HellaSwag | Lambada | 
| GigaVerbo-v2 (Edu) | 1.5B | 46B | 39.31 | 32.80 | 57.90 | 82.00 | 44.90 | 37.70 | 
| Curió-1.1b | 1.1B | 1.15T | 39.16 | 30.40 | 59.20 | 75.00 | 49.50 | 46.70 | 
| GigaVerbo-v2 (Edu+Synth) | 1.5B | 46B | 37.49 | 34.40 | 57.90 | 75.00 | 46.00 | 39.00 | 
| Curió-edu-1b1 | 1.1B | 1.02T | 34.77 | 32.20 | 54.90 | 69.00 | 46.30 | 42.90 | 
| GigaVerbo-v2 (Synth) | 1.5B | 46B | 33.86 | 32.60 | 56.10 | 72.00 | 43.90 | 33.90 |

