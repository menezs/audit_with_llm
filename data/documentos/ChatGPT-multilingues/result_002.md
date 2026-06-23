## 1 Overview
In this work, we introduce Tucano 2, a new generation of open Portuguese LLMs that substantially extends our earlier efforts. We construct a large-scale, high-quality Portuguese corpus of approximately 320 billion tokens, enriched with educational and toxicity annotations and complemented by 9.3 billion synthetic tokens to mitigate domain gaps. To support data curation, we develop auxiliary datasets and train specialized annotation models for educational content, toxicity, and instruction quality.

## Abstract
We present Tucano 2, a fully open suite of large language models (LLMs) with 0.5-3.7 billion parameters, designed to address certain gaps in open-source development for Portuguese LLMs.

## 8.2 Tokenizer Transplantation (OMP)
Using the mergekit-tokensurgeon utility (goddard2025arceesmergekittoolkitmerging), we transplant our 49K-token Portuguese-optimized tokenizer into three Qwen3 base models (0.6B, 1.7B, 4B). The vocabulary reduction from 151K to 49K removes approximately 68% of embedding parameters, yielding the Tucano2-qwen models: Tucano2-qwen-0.5B-Base (from Qwen3-0.6B-Base), Tucano2-qwen-1.5B-Base (from Qwen3-1.7B-Base), and Tucano2-qwen-3.7B-Base (from Qwen3-4B-Base).

## 11 Conclusion
In this work, we presented Tucano 2, a fully open suite of Portuguese large language models spanning 0.5B to 3.5B parameters, accompanied by the complete stack of artifacts required for reproducible development: large-scale pretraining corpora (GigaVerbo-v2, GigaVerbo-v2 Synth), annotation and filtering models, supervised fine-tuning and preference datasets (GigaVerbo-v2 SFT, GigaVerbo-v2 Preferences), a Portuguese evaluation suite, and all training recipes and code—released under permissive licenses.

## 4.2 Evaluation Results
We evaluated our tokenizer alongside several recent multilingual and Portuguese-adapted models on a corpus of 600,000 Portuguese words. Table 1 presents a summary of key results. Our Tucano 2 tokenizer achieves the lowest fertility (1.51) and highest compression efficiency (2.88 characters per token), outperforming all compared tokenizers. Detailed evaluation results on mixed (Portuguese, English, and code) data, as well as compute cost estimates based on fertility values, are provided in Appendix F.

## 9.4.2 Think Variants
Despite training on substantially less reasoning data and operating under a constrained 4,096-token context window (roughly half the inference budget used to evaluate the competing models), Tucano2-qwen-3.7B-Think achieves the highest Knowledge & Reasoning NPM (54.07), surpassing both Qwen3-4B (40.97) and SmolLM3-3B (46.28) on benchmarks including OAB, ARC-Challenge, BELEBELE, and MMLU—while reasoning entirely in Portuguese.

## J.5 Performance vs. Compute
| Params (B) | PT Tokens (B) | CPT Tokens (B) | Total Tokens (B) | PT FLOPs | CPT FLOPs | Total FLOPs | NPM | |
| Tucano2-qwen-3.7B-Base | 3.7 | 36,000 | 50 | 36,050 | 8.64e+23 | 1.11e+21 | 8.65e+23 | 59.21 | 
| Qwen2.5-7B | 7.0 | 18,000 | — | 18,000 | 7.56e+23 | — | 7.56e+23 | 57.97 | 
| Qwen3-4B-Base | 4.0 | 36,000 | — | 36,000 | 8.64e+23 | — | 8.64e+23 | 57.86 | 
| SmolLM3-3B-Base | 3.0 | 11,200 | — | 11,200 | 2.02e+23 | — | 2.02e+23 | 50.25 |

## 11 Conclusion
Our pretraining and continual pretraining strategies demonstrate that carefully curated, language-specific data pipelines and efficient tokenization can yield models that outperform or match multilingual baselines. In particular, Tucano2-qwen-3.7B-Instruct achieves the highest Knowledge & Reasoning score among all models in the 3–4B parameter range, while Tucano2-qwen-3.7B-Think produces chain-of-thought reasoning entirely in Portuguese, a capability largely absent from prior open Portuguese models.

## 4.4 Training from Scratch x Continued Pretraining
Figure 6 illustrates the NPM during our from-scratch training. The gains are generally increasing but show high variance. Notably, around the 200 billion tokens mark, approaching the end of the two epochs, some checkpoints demonstrate performance comparable to Tucano 1.1B, a recent Portuguese LLM trained from scratch on 250 billion tokens using the Gigaverbo dataset.

## J.4.2 Hard Set
| Qwen2.5-0.5B | 32.55 | 38.91 | 35.90 | 49.56 | 41.17 | 
| Curió-1.1B | 21.56 | 21.06 | 23.10 | 22.89 | 26.35 | 
| Tucano-2b4 | 25.45 | 21.62 | 26.74 | 25.89 | 26.24 | 
| Curió-Edu-1B | 23.50 | 19.87 | 25.01 | 26.22 | 25.43 | 
| Llama-3.2-1B | 24.06 | 23.93 | 26.06 | 33.33 | 28.51 | 
| Tucano-1b1 | 25.45 | 21.55 | 26.38 | 25.67 | 25.26 | 
| Tucano-630m | 26.70 | 21.69 | 26.92 | 27.33 | 25.60 | 
| Carvalho-pt-gl-1.3B | 19.33 | 18.12 | 22.32 | 26.44 | 24.82 |

## 9.4.3 Long-Context Evaluation
| Model | 1024 | 2048 | 4096 | 
| Qwen3-4B | 0.966 | 0.984 | 0.979 | 
| Qwen3-1.7B | 0.977 | 0.930 | 0.961 | 
| Qwen3-0.6B | 0.924 | 0.861 | 0.885 | 
| Tucano2-qwen-3.7B-Think | 0.817 | 0.765 | 0.707 | 
| Tucano2-qwen-3.7B-Instruct | 0.795 | 0.710 | 0.686 | 
| Tucano2-qwen-1.5B-Think | 0.603 | 0.501 | 0.440 | 
| Tucano2-qwen-1.5B-Instruct | 0.573 | 0.494 | 0.421 | 
| Tucano2-qwen-0.5B-Instruct | 0.607 | 0.481 | 0.382 | 
| Tucano2-qwen-0.5B-Think | 0.471 | 0.364 | 0.293 |

## E.3 Baseline Comparison
| Tucano-2b4 | 2.4B | 500B | 33.55 | 30.40 | 50.30 | 73.00 | 48.80 | 32.40 | 
| Tucano-1b1 | 1.1B | 250B | 29.12 | 30.10 | 48.90 | 68.00 | 44.10 | 28.40 | 
| Llama-3.2-1B (9T) | 1.0B | 9T | 28.32 | 31.70 | 50.00 | 55.00 | 45.30 | 45.60 | 
| GigaVerbo-v2 (Non-Edu) | 1.5B | 46B | 28.05 | 25.60 | 56.50 | 65.00 | 38.30 | 35.20 | 
| GlorIA-1.3B (35B) | 1.3B | 35B | 27.27 | 26.40 | 54.70 | 64.00 | 36.40 | 36.70 | 
| Carvalho_pt-gl-1.3B | 1.3B | 31B | 26.75 | 27.00 | 53.40 | 63.00 | 38.50 | 33.60 |

## Continual pretraining is a compute-efficient path to strong performance.
The entire Tucano-qwen family (three model scales, 50–100B tokens each) was trained for 2,326 kWh, which is only 2.7 the cost of training the 670M Tucano2-0.6B-Base from scratch. Given that the 3.7B Tucano-qwen models surpass substantially larger baselines on Portuguese benchmarks (Section 8), continual pretraining with tokenizer transplantation is a promising, energy-efficient strategy for language adaptation.

## L.7.2 Think Variants
| BLUEX | ENEM | OAB | ARC | BELEBELE | MMLU | IFEval | GSM8K | |
| Tucano2-qwen-3.7B-Think | 63.00 | 71.52 | 53.76 | 55.38 | 83.56 | 61.18 | 31.67 | 56.70 | 
| SmolLM3-3B | 48.82 | 60.60 | 42.19 | 52.56 | 77.78 | 52.82 | 64.67 | 72.15 | 
| Qwen3-4B | 78.30 | 85.23 | 47.97 | 39.66 | 23.00 | 31.53 | 84.00 | 77.02 | 
| Qwen3-1.7B | 68.29 | 72.50 | 39.32 | 35.64 | 22.89 | 22.85 | 68.33 | 71.69 | 
| Tucano2-qwen-1.5B-Think | 39.22 | 39.89 | 34.26 | 42.82 | 67.67 | 43.30 | 33.67 | 22.83 |

## I.6.3 Comparisons
| ARC-C | CALAME | Global-PIQA | HellaSwag | Lambada | |
| Qwen3-0.6B | 36.92 | 45.95 | 54 | 40.33 | 41.78 | 
| Tucano2-0.6B | 37.01 | 57.61 | 79 | 47.74 | 39.45 | 
| Qwen2.5-0.5B | 28.46 | 44.89 | 44 | 37.7 | 39.08 | 
| Curió-1.1B | 30.43 | 59.25 | 75 | 49.45 | 46.69 | 
| Tucano-2b4 | 30.43 | 50.34 | 73 | 48.85 | 32.39 | 
| Curió-Edu-1B | 32.22 | 54.91 | 69 | 46.3 | 42.93 | 
| Carvalho-1.3B | 27.01 | 53.42 | 63 | 38.53 | 33.59 | 
| GlorIA-1.3B | 26.41 | 54.67 | 64 | 36.35 | 36.68 |

## Benchmark Performance.
| Model | Total Avg. | Easy Set | Hard Set | 
| Qwen3-0.6B-Base | 29.40 | 26.41 | 32.38 | 
| Tucano2-0.6B-Base | 20.64 | 40.28 | 0.99 | 
| Qwen2.5-0.5B | 19.89 | 18.70 | 21.09 | 
| Curió-1.1B | 19.23 | 39.16 | |
| Tucano-2b4 | 17.88 | 33.55 | 2.20 | 
| Curió-Edu-1B | 17.72 | 34.77 | 0.67 | 
| Carvalho-pt-gl-1.3B | 12.54 | 26.75 | |
| GlorIA-1.3B | 5.93 | 27.27 |

## 4.4 Training from Scratch x Continued Pretraining
Our model, trained from scratch on 120 billion Portuguese tokens, achieves an NPM of 11.7. Doubling the training size by performing an additional epoch on the ClassiCC-PT dataset yields an extra 3.2 NPM points, bringing the total to 14.9. This score is comparable to that achieved by Tucano 1.1B [Corrêa et al.,, 2024], which is expected, as both models were trained on a similar number of Portuguese tokens, although using different datasets.

## I.6.3 Comparisons
| BLUEX | ENEM | OAB | Belebele | MMLU | |
| Qwen3-0.6B | 42.98 | 49.48 | 40.46 | 65 | 43.54 | 
| Tucano2-0.6B | 21.14 | 23.58 | 23.28 | 26.22 | 27.18 | 
| Qwen2.5-0.5B | 32.55 | 38.91 | 35.9 | 49.56 | 41.17 | 
| Curió-1.1B | 21.56 | 21.06 | 23.1 | 22.89 | 26.35 | 
| Tucano-2b4 | 25.45 | 21.62 | 26.74 | 25.89 | 26.24 | 
| Curió-Edu-1B | 23.5 | 19.87 | 25.01 | 26.22 | 25.43 | 
| Carvalho-1.3B | 19.33 | 18.12 | 22.32 | 26.44 | 24.82 | 
| GlorIA-1.3B | 4.31 | 2.52 | 4.69 | 22.78 | 23.69 |

## 10.2 Resource Consumption Beyond Carbon
| Family | Params | Base | Instruct | Think | 
| Tucano2-0.6 | 670M | 408B | – | – | 
| Tucano2-qwen-0.5 | 490M | 50B | 4.5B | 250M | 
| Tucano2-qwen-1.5 | 1.5B | 100B | 4.5B | 250M | 
| Tucano2-qwen-3.7 | 3.7B | 50B | 4.5B | 250M |

## J.5 Performance vs. Compute
| Qwen2.5-3B | 3.0 | 18,000 | — | 18,000 | 3.24e+23 | — | 3.24e+23 | 50.15 | 
| Tucano2-qwen-1.5B-Base | 1.5 | 36,000 | 100 | 36,100 | 3.67e+23 | 9.0e+20 | 3.68e+23 | 47.89 | 
| Curió-Edu-7B | 7.0 | 2,000 | 20 | 2,020 | 8.40e+22 | 8.40e+20 | 8.48e+22 | 45.66 | 
| Qwen3-1.7B-Base | 1.7 | 36,000 | — | 36,000 | 3.67e+23 | — | 3.67e+23 | 44.48 | 
| Curió-7B | 7.0 | 2,000 | 150 | 2,150 | 8.40e+22 | 6.30e+21 | 9.03e+22 | 42.78 | 
| Llama-3.2-3B | 3.0 | 9,000 | — | 9,000 | 1.62e+23 | — | 1.62e+23 | 40.50 |

