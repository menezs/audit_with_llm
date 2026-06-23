## 4.2 Evaluation Results
We evaluated our tokenizer alongside several recent multilingual and Portuguese-adapted models on a corpus of 600,000 Portuguese words. Table 1 presents a summary of key results. Our Tucano 2 tokenizer achieves the lowest fertility (1.51) and highest compression efficiency (2.88 characters per token), outperforming all compared tokenizers. Detailed evaluation results on mixed (Portuguese, English, and code) data, as well as compute cost estimates based on fertility values, are provided in Appendix F.

## 4.2 Evaluation Results
| Model | Tokens | Vocab Size | SF | PCW | Chars/Token | 
| Tucano2-0.6B-Base | 906,049 | 49,152 | 1.51 | 0.56 | 2.88 | 
| GlorIA-1.3B | 950,349 | 50,258 | 1.58 | 0.47 | 3.04 | 
| Llama-3.2-1B | 1,147,831 | 128,256 | 1.91 | 0.61 | 2.72 | 
| SmolLM3-3B-Base | 1,147,831 | 128,256 | 1.91 | 0.61 | 2.72 | 
| OLMo-2-0425-1B | 1,150,948 | 100,278 | 1.92 | 0.61 | 2.71 | 
| Qwen3-0.6B | 1,155,951 | 151,669 | 1.93 | 0.61 | 2.68 | 
| Curió-1.1b | 1,304,472 | 32,000 | 2.17 | 0.55 | 3.09 |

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

## Network Interconnect.
- 
• 
Data Processing: Quality filtering, deduplication, and tokenization were conducted primarily on IntelSR, LM, and VLM partitions, utilizing high core counts and large memory capacities for parallel processing of our datasets. 
- 
• 
Annotation and Filtering: Learned filter training and synthetic data generation used the MLGPU partition (A40 nodes), balancing GPU capacity with cost efficiency for inference workloads. 
- 
•

## 8.2 Tokenizer Transplantation (OMP)
Using the mergekit-tokensurgeon utility (goddard2025arceesmergekittoolkitmerging), we transplant our 49K-token Portuguese-optimized tokenizer into three Qwen3 base models (0.6B, 1.7B, 4B). The vocabulary reduction from 151K to 49K removes approximately 68% of embedding parameters, yielding the Tucano2-qwen models: Tucano2-qwen-0.5B-Base (from Qwen3-0.6B-Base), Tucano2-qwen-1.5B-Base (from Qwen3-1.7B-Base), and Tucano2-qwen-3.7B-Base (from Qwen3-4B-Base).

## D.2 Statistics
| Historinhas | 715,578 | 178,535,564 | 
| FinePersonas | 443,729 | 85,060,998 | 
| Baixe Livros | 16,370 | 9,712,263 | 
| Stanford Encyclopedia of Philosophy | 1,750 | 2,427,175 | 
| Total | 11,237,546 | 9,321,750,967 | 

Figure D.3 provides visual representations of the token distributions across generators and seed datasets.

## Quality Filtering and Decontamination.
For each synthetic sample, we extracted all contiguous sequences of tokenizer output tokens (-grams) of length  and checked their membership in a benchmark index constructed in the same token space; any samples flagged as non-members were removed. This approach is similar to that of muennighoff2025s1simpletesttimescaling. We also applied approximate matching in token space to account for minor variations (e.g., punctuation differences or single-token substitutions).

## H.2 Software Stack: the Foundry
Datasets (lhoest-etal-2021-datasets): Provides efficient data loading and processing for large-scale corpora, with support for streaming, memory-mapped access, and distributed caching. We use Datasets extensively for managing training data and evaluation benchmarks. 
- 
• 
SentencePiece (kudo2018sentencepiece): Implements unsupervised text tokenization with efficient training on large corpora. 
- 
•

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

## 4.1 Training Procedure
We trained our tokenizer using the SentencePiece library (kudo2018sentencepiece), an unsupervised text tokenizer that enables purely end-to-end systems without language-specific pre- or post-processing. SentencePiece is implemented in C++ with multi-threaded training support, allowing efficient processing of large-scale corpora. We constructed a training corpus with a 40-40-20 mixture of Portuguese, English, and code:

## D.1 Data Sources
Table D.5 lists the 15 seed datasets used to provide context and content variety for synthetic generation. Each seed dataset was selected to cover specific domains or generation tasks, including educational content, scientific articles, and legal text.

## Stage 2 (Stable):
60,000 steps, 140B tokens. The learning rate remains stable at the peak value. The mixture becomes more diverse: 54% Portuguese web text (GigaVerbo-v2, education score 4, repeated 2), 14% Portuguese synthetic data (GigaVerbo-v2 Synth, repeated 2), 21% English synthetic data (Cosmopedia-v2), 10% English educational content (FineWeb-Edu), 8% reasoning traces (OpenScience, Big Reasoning Traces, Math Meta Reasoning), and 5% mathematical content (FineMath).

## Stage 3 (1-sqrt Decay):
35,000 steps, 74B tokens. The learning rate is annealed from the peak value using a 1-sqrt decay schedule. We further increase Portuguese content to 75%: 36% web text (GigaVerbo-v2, education score 4) and 39% synthetic data (GigaVerbo-v2 Synth, repeated 3), complemented by 15% English reasoning traces and 10% English mathematical content. This final stage emphasizes the use of high-quality Portuguese data and reasoning capabilities.

## F.2 Evaluation on Mixed-Language Text
To assess tokenizer performance on our intended pretraining mixture, we evaluated all tokenizers on a mixed corpus of 600,000 words comprising Portuguese, English, and code snippets in proportions representative of our training data. Results are presented in Table F.11.

## 7.4 Training Recipe
Throughout all stages, we maintain a Portuguese-dominant mixture (63% overall) and supplement with high-quality English educational content (FineWeb-Edu (penedo2024finewebdatasetsdecantingweb), FineMath), synthetic data (Cosmopedia-v2 (allal2024cosmopedia), GigaVerbo-v2 Synth), and reasoning-focused datasets (OpenScience, Big Reasoning Traces, Math Meta Reasoning Filtered). The total training volume is approximately 408 billion tokens, distributed across 195,000 optimization steps.

## 4.2 Evaluation Results
These efficiency gains compound across pretraining, fine-tuning, and inference, making our tokenizer a cost-effective option for Portuguese language modeling.

## 8.1 Motivation
However, the Qwen3 series employs a vocabulary of 151K tokens—approximately three times that of our Portuguese-optimized tokenizer (Section 4). This large, multilingual vocabulary introduces significant inefficiencies for Portuguese-focused tasks: many tokens are irrelevant to Portuguese, inflating memory consumption during training and reducing inference throughput.

## Quality filtering.
Samples scoring below 3.5 were removed, followed by benchmark decontamination and language filtering. The resulting dataset comprises 4.1M examples (2.15B tokens); full statistics are in Table 4.

## 10.1 Democratizing Language Technology
This involves exploring advanced techniques such as adapter-based transfer, meta-learning for cross-lingual adaptation, and developing robust interlingua representations that capture universal linguistic properties. Furthermore, addressing the scarcity of data in low-resource languages necessitates sophisticated data augmentation and generation methods.

## F.1 Evaluations on Portuguese-Only Text
Table F.10 presents tokenization metrics on a corpus of 600,000 Portuguese words.

