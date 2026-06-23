## 8.2 Tokenizer Transplantation (OMP)
Using the mergekit-tokensurgeon utility (goddard2025arceesmergekittoolkitmerging), we transplant our 49K-token Portuguese-optimized tokenizer into three Qwen3 base models (0.6B, 1.7B, 4B). The vocabulary reduction from 151K to 49K removes approximately 68% of embedding parameters, yielding the Tucano2-qwen models: Tucano2-qwen-0.5B-Base (from Qwen3-0.6B-Base), Tucano2-qwen-1.5B-Base (from Qwen3-1.7B-Base), and Tucano2-qwen-3.7B-Base (from Qwen3-4B-Base).

## **5.2 Results and Analysis**
These single-character inputs differ from the non-spaced inputs used during pretraining, which would be chunked into groups of characters by the tokenizer with corresponding embeddings. By splitting into single characters, we don’t allow the model to the use embeddings learned for chunks of characters. This is a likely major cause of the drop in exact match accuracy for Japanese from 58.3% when training on the full dataset to 9.4% for zero shot.

## **4.4. Machine-translated tasks**
|MNLI<br>_matched|–|9.82k|9.8k|649.4k|pt-PT<br>pt-BR|660.6k<br>661.4k|0%<br>4%|0%<br>0%|0%<br>0%|
|MNLI<br>_mismatched|–|9.83k|9.85k|680.6k|pt-PT<br>pt-BR|710.3k<br>705.3k|6%<br>4%|0%<br>0%|0%<br>0%|
|QNLI|105k|5.46k|5.46k|4.82M|pt-PT<br>pt-BR|5.22M<br>5.14M|2%<br>0%|2%<br>0%|2%<br>0%|
|RTE|2.49k|277|3k|333.8k|pt-PT<br>pt-BR|364.4k<br>360.8k|2%<br>2%|0%<br>0%|0%<br>0%|
|WNLI|635|71|146|29.7k|pt-PT<br>pt-BR|30.2k<br>29.5k|6%<br>8%|4%<br>6%|4%<br>6%|

## I.1 Architecture
| Parameter | Value | 
| Total Parameters | 670,127,616 | 
| Architecture | Llama | 
| Hidden Activation | SwiGLU | 
| Normalization | RMSNorm | 
| Positional Embeddings | RoPE | 
| Hidden Layer Size () | 1,536 | 
| Feed-Forward (Intermediate) Size | 3,072 | 
| Maximum Context Length | 4,096 tokens | 
| Number of Attention Heads | 16 | 
| Number of Layers () | 28 | 
| Attention Head Dimension | 96 | 
| Number of Key/Value Heads (GQA) | 8 | 
| Tied Input/Output Embeddings | True |

## **5.2 Results and Analysis**
|mT5 Base<br>Text-to-Text<br>mT5 Base<br>Encoder-Only<br>XLM-R Base|87.9_±_1.2<br>79.0_±_1.5<br>85.3_±_0.2<br><br>|86.8_±_0.7<br>67.6_±_0.4<br>76.8_±_0.1<br><br>|73.4_±_1.6<br>58.3_±_1.8<br>66.6_±_0.2<br><br>|

## **E A summary of model performance on language characteristics**
|es-ES|66.2_±_1.7|64.3_±_1.7|62.8_±_1.7|50.4_±_1.8|39.7_±_1.8|47.6_±_1.8|
|fr-FR|66.2_±_1.7|65.1_±_1.7|62.2_±_1.7|47.2_±_1.8|39.5_±_1.8|48.6_±_1.8|
|bn-BD|66.2_±_1.7|66.0_±_1.7|63.4_±_1.7|27.3_±_1.6|21.6_±_1.5|36.3_±_1.7|
|hy-AM|66.1_±_1.7|65.8_±_1.7|63.1_±_1.7|34.8_±_1.7|26.3_±_1.6|39.0_±_1.8|
|mn-MN|66.0_±_1.7|65.4_±_1.7|63.4_±_1.7|24.3_±_1.5|16.4_±_1.3|33.3_±_1.7|
|fa-IR|65.9_±_1.7|67.3_±_1.7|67.0_±_1.7|38.7_±_1.8|31.5_±_1.7|49.6_±_1.8|

## **E A summary of model performance on language characteristics**
|lv-LV|67.0_±_1.7|67.0_±_1.7|66.6_±_1.7|34.3_±_1.7|27.4_±_1.6|37.8_±_1.7|
|it-IT|66.8_±_1.7|64.8_±_1.7|63.1_±_1.7|45.1_±_1.8|38.1_±_1.7|45.2_±_1.8|
|all|66.6_±_0.2|65.9_±_0.2|63.7_±_0.2|34.7_±_0.2|28.8_±_0.2|38.7_±_0.2|
|jv-ID|66.6_±_1.7|65.4_±_1.7|59.3_±_1.8|19.0_±_1.4|15.3_±_1.3|11.7_±_1.2|
|sq-AL|66.5_±_1.7|65.1_±_1.7|63.6_±_1.7|35.5_±_1.7|28.9_±_1.6|35.1_±_1.7|
|he-IL|66.2_±_1.7|65.9_±_1.7|64.5_±_1.7|28.1_±_1.6|26.6_±_1.6|37.8_±_1.7|

## I.4.1 Language Proportions per Stage
| Stage | Portuguese (%) | English (%) | Steps | Total Tokens | 
| Warmup+Stable | 61% (180B) | 39% (112B) | 100,000 | 292B | 
| Stable | 54% (76B) | 46% (64B) | 60,000 | 140B | 
| 1-sqrt-Decay | 75% (58B) | 25% (20B) | 35,000 | 74B | 
| Total | 63% (314B) | 37% (196B) | 195,000 | 408B |

## 7.3 Training Configuration
Following recent best practices (olmo20252olmo2furious; bakouch2025smollm3), we exclude embeddings from weight decay to enhance training stability. We perform checkpointing every 5,000 optimization steps, enabling regular performance evaluation and flexible resumption. Complete hyperparameter settings and scaling law derivations are provided in Appendix I.3.

## **E A summary of model performance on language characteristics**
|el-GR|85.8_±_1.3|86.6_±_1.2|86.2_±_1.2|71.9_±_1.6|69.8_±_1.6|74.0_±_1.6|
|vi-VN|85.8_±_1.3|87.2_±_1.2|86.3_±_1.2|64.2_±_1.7|62.7_±_1.7|79.2_±_1.5|
|hi-IN|85.6_±_1.3|86.2_±_1.2|85.8_±_1.3|62.4_±_1.7|59.3_±_1.8|74.8_±_1.6|
|hu-HU|85.4_±_1.3|86.9_±_1.2|86.2_±_1.2|68.0_±_1.7|66.4_±_1.7|77.1_±_1.5|
|all|85.3_±_0.2|86.1_±_0.2|85.1_±_0.2|62.9_±_0.2|61.2_±_0.2|70.6_±_0.2|
|is-IS|85.3_±_1.3|85.9_±_1.3|85.3_±_1.3|59.0_±_1.8|55.9_±_1.8|66.7_±_1.7|

## **E A summary of model performance on language characteristics**
|es-ES|86.7_±_1.2|86.8_±_1.2|86.9_±_1.2|76.6_±_1.5|75.9_±_1.5|78.8_±_1.5|
|pt-PT|86.7_±_1.2|86.9_±_1.2|86.7_±_1.2|74.0_±_1.6|74.5_±_1.6|79.5_±_1.5|
|fa-IR|86.3_±_1.2|87.2_±_1.2|87.0_±_1.2|69.0_±_1.7|66.3_±_1.7|81.1_±_1.4|
|pl-PL|86.3_±_1.2|87.1_±_1.2|85.8_±_1.3|76.4_±_1.5|74.1_±_1.6|80.7_±_1.4|
|de-DE|86.2_±_1.2|86.8_±_1.2|85.7_±_1.3|77.3_±_1.5|73.9_±_1.6|77.6_±_1.5|
|az-AZ|86.2_±_1.2|86.4_±_1.2|86.2_±_1.2|57.0_±_1.8|55.5_±_1.8|70.9_±_1.6|

## **E A summary of model performance on language characteristics**
||||Intent Accuracy|(%)|||
|---|---|---|---|---|---|---|
||mT5 T2T Full|mT5 Enc Full|XLM-R Full|mT5 T2T Zero|mT5 Enc Zero|XLM-R Zero|
|en-US|87.9_±_1.2|89.0_±_1.1|88.3_±_1.2||||
|sv-SE|87.8_±_1.2|88.5_±_1.1|87.9_±_1.2|77.1_±_1.5|76.0_±_1.5|85.2_±_1.3|
|nb-NO|87.6_±_1.2|87.7_±_1.2|87.3_±_1.2|76.3_±_1.5|72.8_±_1.6|83.6_±_1.3|
|da-DK|87.5_±_1.2|88.0_±_1.2|86.9_±_1.2|76.8_±_1.5|73.4_±_1.6|83.1_±_1.3|
|ro-RO|87.2_±_1.2|87.0_±_1.2|86.9_±_1.2|73.0_±_1.6|70.1_±_1.6|80.8_±_1.4|

## **E A summary of model performance on language characteristics**
|Dropout, Attention|[0.0, 0.5, 0.05]||[0.0, 0.5, 0.05]|
||quniform||quniform|
||0.35||0.4|
|Dropout, Feedforward|[0.0, 0.5, 0.05]|[0.0, 0.5, 0.05]|[0.0, 0.5, 0.05]|
||quniform|quniform|quniform|
||0.25|0.2|0.2|
|Encoder Layer Used|[7, 8, 9, 10, 11]||[7, 8, 9, 10, 11]|
||choice||choice|
||10||8|
|Freeze Layers|[xlmr.embeddings.word_embeddings.weight,|[shared.weight,|[mt5.shared.weight,|
||null]|shared.weight + lm_head.weight, null]|null]|
||choice|choice|choice|

## E.1 Model Architecture and Training Configuration
| Category | Parameter | Value | 
| Model Architecture | Vocabulary Size | 49,152 | 
| Hidden Layers | 28 | |
| Attention Heads | 16 | |
| Key-Value Heads | 8 | |
| Head Dimension | 128 | |
| Hidden Size | 2,048 | |
| Intermediate Size | 6,144 | |
| Max Position Embeddings | 4,096 | |
| Tie Word Embeddings | True | |
| Hidden Activation | SwiGLU | |
| RoPE Theta | 50,000.0 | |
| RMS Norm Epsilon | 1e-6 | |
| Training Configuration | Parallelism Strategy | DDP | 
| Activation Checkpointing | False | |

## **E A summary of model performance on language characteristics**
|||Exact Match Accuracy (%)|Exact Match Accuracy (%)|Exact Match Accuracy (%)|||
|---|---|---|---|---|---|---|
||mT5 T2T Full|mT5 Enc Full|XLM-R Full|mT5 T2T Zero|mT5 Enc Zero|XLM-R Zero|
|th-TH|73.4_±_1.6|72.3_±_1.6|70.1_±_1.6|33.5_±_1.7|40.8_±_1.8|46.3_±_1.8|
|en-US|72.5_±_1.6|72.0_±_1.6|69.7_±_1.7||||
|sv-SE|71.2_±_1.6|70.6_±_1.6|69.7_±_1.7|53.2_±_1.8|44.3_±_1.8|57.9_±_1.8|
|da-DK|70.2_±_1.6|70.3_±_1.6|68.2_±_1.7|47.6_±_1.8|41.0_±_1.8|54.4_±_1.8|

## **4.4. Machine-translated tasks**
|**Task**|**Train**|**Val**|**Test**|**Tokens(en)**|**Version**|**Tokens(pt)**|**mt**_e_|**lab**_e_|**low**_q_|
|---|---|---|---|---|---|---|---|---|---|
|SST-2|67.3k|872|1.82k|686.1k|pt-PT<br>pt-BR|725.3k<br>724.9k|4%<br>4%|0%<br>0%|0%<br>0%|
|MRPC|3.67k|408|1.73k|254.3k|pt-PT<br>pt-BR|287.2k<br>284.7k|4%<br>6%|0%<br>0%|2%<br>2%|
|STS-B|5.75k|1.5k|1.38k|197.5k|pt-PT<br>pt-BR|220.6k<br>217.8k|2%<br>2%|0%<br>0%|0%<br>0%|

## H.3.1 Experimental Setup
| Model Configuration | |
| Parameters | 7 billion | 
| Architecture | Llama (32 layers, 4096 hidden dim, 32 attn heads) | 
| Sequence Length | 4096 tokens | 
| Vocabulary Size | 49,152 tokens | 
| Activation Function | SwiGLU | 
| Position Embedding | RoPE (Rotary Position Embedding) | 
| Normalization | RMSNorm | 
| Training Configuration | |
| Parallelism Strategy | FSDP with ZeRO Stage 3 (full parameter sharding) | 
| Precision | BF16 mixed precision with TF32 matrix multiplications |

## Experimental Setup.
We trained two 0.6B-parameter models (identical architecture to Tucano2-0.6B-Base) for 12,000 optimization steps, corresponding to approximately 25 billion tokens (global batch size: 2,097,152 tokens). Both runs used the warmup-stable-decay learning rate schedule (hagele2024scalinglawscomputeoptimaltraining) with 2,000 warmup steps, 9,000 stable steps, and approximately 1,000 cooldown steps (1-sqrt Decay). The AdamW configuration used a maximum learning rate of , while the Muon configuration used .

## 7.4 Training Recipe
Throughout all stages, we maintain a Portuguese-dominant mixture (63% overall) and supplement with high-quality English educational content (FineWeb-Edu (penedo2024finewebdatasetsdecantingweb), FineMath), synthetic data (Cosmopedia-v2 (allal2024cosmopedia), GigaVerbo-v2 Synth), and reasoning-focused datasets (OpenScience, Big Reasoning Traces, Math Meta Reasoning Filtered). The total training volume is approximately 408 billion tokens, distributed across 195,000 optimization steps.

## **E A summary of model performance on language characteristics**
||xlmr.embeddings.word_embeddings.weight|null|mt5.shared.weight|
|Generation Num Beams||[1, 2, 3]||
|||choice||
|||3||
|Gradient Accumulation Steps|[1, 2, 4, 8, 16, 32]|[4, 8, 16, 32, 64]|[4, 8, 16, 32, 64]|
||choice|choice|choice|
||8|64|32|
|Hid Dim Class Head|[728, 1024, 2048, 3072, 4096, 8192, 16384]||[256, 512, 728, 1024, 2048]|
||choice||choice|
||8192||2048|
|Intent Class Pooling|[frst, max, mean]||[frst, max, mean]|
||choice||choice|
||max||mean|

