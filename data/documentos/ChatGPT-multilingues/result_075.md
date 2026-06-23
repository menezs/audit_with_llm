## 2.1 Language Specialization
Several recent studies have focused on developing specialized language models for Portuguese at varying scales [Souza et al.,, 2020; Santos et al.,, 2024; Rodrigues et al.,, 2023; Lopes et al.,, 2024]. The Sabia models (7B and 65B) are based on Llama 7B and 65B, respectively, and are further trained on 10 billion tokens from ClueWeb-A, resulting in substantial performance gains.

## References
- Team (2024a) Qwen Team. Qwen1.5-moe: Matching 7b model performance with 1/3 activated parameters", February 2024a. URL https://qwenlm.github.io/blog/qwen-moe/.
- Team (2024b) The Mosaic Research Team. Dbrx: A new state-of-the-art open llm, March 2024b. URL https://www.databricks.com/blog/introducing-dbrx-new-state-art-open-llm.
- 
Thapliyal et al. (2022)
Ashish V. Thapliyal, Jordi Pont-Tuset, Xi Chen, and Radu Soricut.
Crossmodal-3600: A massively multilingual multimodal evaluation dataset.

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

## J.5 Performance vs. Compute
| Params (B) | PT Tokens (B) | CPT Tokens (B) | Total Tokens (B) | PT FLOPs | CPT FLOPs | Total FLOPs | NPM | |
| Tucano2-qwen-3.7B-Base | 3.7 | 36,000 | 50 | 36,050 | 8.64e+23 | 1.11e+21 | 8.65e+23 | 59.21 | 
| Qwen2.5-7B | 7.0 | 18,000 | — | 18,000 | 7.56e+23 | — | 7.56e+23 | 57.97 | 
| Qwen3-4B-Base | 4.0 | 36,000 | — | 36,000 | 8.64e+23 | — | 8.64e+23 | 57.86 | 
| SmolLM3-3B-Base | 3.0 | 11,200 | — | 11,200 | 2.02e+23 | — | 2.02e+23 | 50.25 |

## Model Selection.
| LLaMA 3.1-8B Team (2024a) | 31.3 | 27.8 | 23.5 | 60.5 | 19.3 | 35.0 | 38.5 | 29.3 | 17.0 | ||||||||||
| Gervasio-8B Santos et al. (2024) | 31.1 | 29.0 | 22.8 | 61.8 | 17.0 | 38.3 | 39.5 | 25.8 | 15.0 | ||||||||||
| Qwen 2.5-7B Yang et al. (2024) | 31.0 | 26.3 | 24.0 | 63.0 | 11.0 | 42.8 | 38.3 | 32.3 | 10.3 | ||||||||||
| Qwen 3-8B Team (2025c) | 49.8 | 44.8 | 35.8 | 77.5 | 31.0 | 70.3 | 53.8 | 44.5 | 41.0 | ||||||||||

## References
- Colombo et al., [2024] Colombo, P., Pires, T. P., Boudiaf, M., Culver, D., Melo, R., Corro, C., Martins, A. F., Esposito, F., Raposo, V. L., Morgado, S., et al. (2024). SaulLM-7B: A Pioneering Large Language Model for Law. arXiv preprint arXiv:2403.03883, pages 1–13.
- Corrêa et al., [2024] Corrêa, N. K., Sen, A., Falk, S., and Fatimah, S. (2024). Tucano: Advancing Neural Text Generation for Portuguese. arXiv preprint arXiv:2411.07854, pages 1–34.

## J.5 Performance vs. Compute
| Curió-1.1B | 1.1 | 1,000 | 150 | 1,150 | 6.60e+21 | 9.90e+20 | 7.59e+21 | 19.23 | 
| Tucano-2b4 | 2.4 | 515 | — | 515 | 7.42e+21 | — | 7.42e+21 | 17.87 | 
| Curió-Edu-1B | 1.1 | 1,000 | 20 | 1,020 | 6.60e+21 | 1.32e+20 | 6.73e+21 | 17.72 | 
| Llama-3.2-1B | 1.0 | 9,000 | — | 9,000 | 5.40e+22 | — | 5.40e+22 | 16.57 | 
| Tucano-1b1 | 1.1 | 250 | — | 250 | 1.65e+21 | — | 1.65e+21 | 15.44 | 
| Tucano-630m | 0.63 | 211 | — | 211 | 7.98e+20 | — | 7.98e+20 | 14.89 |

## J.5 Performance vs. Compute
| Qwen2.5-3B | 3.0 | 18,000 | — | 18,000 | 3.24e+23 | — | 3.24e+23 | 50.15 | 
| Tucano2-qwen-1.5B-Base | 1.5 | 36,000 | 100 | 36,100 | 3.67e+23 | 9.0e+20 | 3.68e+23 | 47.89 | 
| Curió-Edu-7B | 7.0 | 2,000 | 20 | 2,020 | 8.40e+22 | 8.40e+20 | 8.48e+22 | 45.66 | 
| Qwen3-1.7B-Base | 1.7 | 36,000 | — | 36,000 | 3.67e+23 | — | 3.67e+23 | 44.48 | 
| Curió-7B | 7.0 | 2,000 | 150 | 2,150 | 8.40e+22 | 6.30e+21 | 9.03e+22 | 42.78 | 
| Llama-3.2-3B | 3.0 | 9,000 | — | 9,000 | 1.62e+23 | — | 1.62e+23 | 40.50 |

## J.5 Performance vs. Compute
| Granite-3.3-2B | 2.0 | 12,000 | — | 12,000 | 1.44e+23 | — | 1.44e+23 | 39.96 | 
| Tucano2-qwen-0.5B-Base | 0.5 | 36,000 | 50 | 36,050 | 1.30e+23 | 1.50e+20 | 1.30e+23 | 35.35 | 
| Qwen3-0.6B-Base | 0.6 | 36,000 | — | 36,000 | 1.30e+23 | — | 1.30e+23 | 29.39 | 
| Llama-2-7B | 7.0 | 2,000 | — | 2,000 | 8.40e+22 | — | 8.40e+22 | 29.36 | 
| Tucano2-0.6B-Base | 0.6 | 408 | — | 408 | 1.47e+21 | — | 1.47e+21 | 20.63 | 
| Qwen2.5-0.5B | 0.5 | 18,000 | — | 18,000 | 5.40e+22 | — | 5.40e+22 | 19.89 |

## 4.1.3 Datasets with Code and Articles
| name | open-source | entries | language | low% | non-English% | date | used by | 
| Aya Collection (Singh et al., 2024) | ✔ | 513M | 114 | Yes | balance | 2024-02 | N/A | 
| Aya Dataset (Singh et al., 2024) | ✔ | 204K | 65 | Yes | balance | 2024-02 | N/A | 
| Bactrain-X (Li et al., 2023c) | ✔ | 3M | 52 | Yes | balance | 2023-05 | N/A | 
| CAMEL (Li et al., 2023a) | ✔ | 1.6M | multi | No | balance | 2023-03 | N/A | 
| Flan 2021 (Wei et al., ) | ✔ | 62 datasets | multi | N/A | N/A | 2021-09 | Flan LAMDA |

## Model Selection.
| Model | ALBA | 
 | 
 | 
 | 
 | Syntax | Morphology | Lexicology | 
 | ||||||||||
| Fully open models | |||||||||||||||||||
| OLMo 2-7B OLMo et al. (2025) | 16.9 | 9.5 | 9.5 | 43.3 | 4.0 | 24.5 | 26.0 | 14.0 | 4.8 | ||||||||||
| Salamandra-7B Gonzalez-Agirre et al. (2025) | 27.4 | 27.8 | 30.5 | 52.8 | 4.8 | 26.5 | 36.3 | 29.3 | 11.5 | ||||||||||
| EuroLLM-9B Martins et al. (2024) | 38.5 | 41.0 | 40.0 | 67.0 | 11.3 | 43.3 | 44.0 | 47.5 | 13.8 | ||||||||||

## E.3 Baseline Comparison
| Tucano-2b4 | 2.4B | 500B | 33.55 | 30.40 | 50.30 | 73.00 | 48.80 | 32.40 | 
| Tucano-1b1 | 1.1B | 250B | 29.12 | 30.10 | 48.90 | 68.00 | 44.10 | 28.40 | 
| Llama-3.2-1B (9T) | 1.0B | 9T | 28.32 | 31.70 | 50.00 | 55.00 | 45.30 | 45.60 | 
| GigaVerbo-v2 (Non-Edu) | 1.5B | 46B | 28.05 | 25.60 | 56.50 | 65.00 | 38.30 | 35.20 | 
| GlorIA-1.3B (35B) | 1.3B | 35B | 27.27 | 26.40 | 54.70 | 64.00 | 36.40 | 36.70 | 
| Carvalho_pt-gl-1.3B | 1.3B | 31B | 26.75 | 27.00 | 53.40 | 63.00 | 38.50 | 33.60 |

## J.4.2 Hard Set
| Qwen3-1.7B-Base | 57.16 | 65.22 | 45.79 | 77.89 | 55.49 | 
| Curió-7B | 43.39 | 50.59 | 39.68 | 45.33 | 40.83 | 
| Llama-3.2-3B | 50.35 | 53.04 | 39.45 | 68.89 | 48.28 | 
| Granite-3.3-2B | 45.34 | 54.02 | 39.54 | 65.67 | 45.63 | 
| Tucano2-qwen-0.5B-Base | 46.87 | 55.14 | 40.36 | 53.89 | 39.68 | 
| Qwen3-0.6B-Base | 42.98 | 49.48 | 40.46 | 65.00 | 43.54 | 
| Llama-2-7B | 31.29 | 31.77 | 35.49 | 41.44 | 38.64 | 
| Tucano2-0.6B-Base | 21.14 | 23.58 | 23.28 | 26.22 | 27.18 |

## 8.5 Results
| Model | Total Avg. | Easy Set | Hard Set | 
| Tucano2-qwen-3.7B-Base | 59.21 | 57.41 | 61.00 | 
| Qwen2.5-7B | 57.97 | 54.12 | 61.83 | 
| Qwen3-4B-Base | 57.86 | 52.52 | 63.20 | 
| SmolLM3-3B-Base | 50.25 | 54.06 | 46.44 | 
| Qwen2.5-3B | 50.16 | 47.69 | 52.62 | 
| Tucano2-qwen-1.5B-Base | 47.90 | 47.97 | 47.82 | 
| Curió-Edu-7B | 45.66 | 57.46 | 33.87 | 
| Qwen3-1.7B-Base | 44.48 | 40.94 | 48.03 | 
| Curió-7B | 42.79 | 58.97 | 26.60 | 
| Llama-3.2-3B | 40.50 | 43.79 | 37.21 |

## 3.2.4 Quality Annotation via LLM Judges
We fine-tuned several Portuguese encoder-based models—including BERTimbau (souza2020bertimbau), BERTabaporu (costa-etal-2023-bertabaporu), RoBERTaLexPT (garcia2024crawlptlargescalecleanedportugueseweb), RoBERTaCrawlPT (garcia2024crawlptlargescalecleanedportugueseweb), and DeBERTinha (campiotti2023debertinhamultistepapproachadapt)—on the annotated datasets following the training procedure of penedo2024finewebdatasetsdecantingweb.

## J.4.2 Hard Set
| BLUEX | ENEM | OAB | BELEBELE | MMLU | |
| Tucano2-qwen-3.7B-Base | 66.20 | 77.54 | 58.45 | 83.67 | 65.40 | 
| Qwen2.5-7B | 65.92 | 75.02 | 55.03 | 89.67 | 68.55 | 
| Qwen3-4B-Base | 69.96 | 77.61 | 55.58 | 87.89 | 68.59 | 
| SmolLM3-3B-Base | 54.52 | 61.37 | 45.51 | 77.67 | 56.19 | 
| Qwen2.5-3B | 58.28 | 67.32 | 50.34 | 83.22 | 59.79 | 
| Tucano2-qwen-1.5B-Base | 55.91 | 68.72 | 48.29 | 74.00 | 54.04 | 
| Curió-Edu-7B | 47.15 | 58.64 | 43.78 | 53.00 | 45.14 |

## J.4.1 Easy Set
| ARC-C | CALAME | G. PIQA | HellaSwag | LAMBADA | |
| Tucano2-qwen-3.7B-Base | 57.78 | 61.08 | 83 | 65.32 | 62.53 | 
| Qwen2.5-7B | 54.19 | 58.96 | 78 | 67.92 | 59.52 | 
| Qwen3-4B-Base | 54.53 | 57.95 | 77 | 63.19 | 60.37 | 
| SmolLM3-3B-Base | 51.37 | 59.15 | 81 | 65.57 | 59.89 | 
| Qwen2.5-3B | 45.21 | 58.38 | 75 | 59.44 | 57.17 | 
| Tucano2-qwen-1.5B-Base | 48.21 | 59.06 | 77 | 56.25 | 54.20 | 
| Curió-Edu-7B | 50.94 | 60.79 | 86 | 66.48 | 64.62 |

## L.7.2 Think Variants
| BLUEX | ENEM | OAB | ARC | BELEBELE | MMLU | IFEval | GSM8K | |
| Tucano2-qwen-3.7B-Think | 63.00 | 71.52 | 53.76 | 55.38 | 83.56 | 61.18 | 31.67 | 56.70 | 
| SmolLM3-3B | 48.82 | 60.60 | 42.19 | 52.56 | 77.78 | 52.82 | 64.67 | 72.15 | 
| Qwen3-4B | 78.30 | 85.23 | 47.97 | 39.66 | 23.00 | 31.53 | 84.00 | 77.02 | 
| Qwen3-1.7B | 68.29 | 72.50 | 39.32 | 35.64 | 22.89 | 22.85 | 68.33 | 71.69 | 
| Tucano2-qwen-1.5B-Think | 39.22 | 39.89 | 34.26 | 42.82 | 67.67 | 43.30 | 33.67 | 22.83 |

## Model Selection.
| Gemma 2-9B Rivière et al. (2024) | 41.1 | 40.8 | 35.5 | 78.5 | 22.8 | 44.8 | 48.5 | 41.3 | 16.8 | ||||||||||
| Gemma 3-12B Team (2025b) | 51.1 | 52.8 | 41.5 | 85.5 | 34.3 | 58.0 | 56.8 | 50.8 | 29.5 | ||||||||||
| Close source models | |||||||||||||||||||
| GPT-5 OpenAI (2025) | 91.0 | 98.3 | 88.3 | 98.5 | 91.5 | 78.3 | 98.5 | 88.8 | 86.3 | ||||||||||
| Gemini 2.5-Pro Team (2025a) | 90.1 | 96.5 | 85.3 | 98.0 | 85.3 | 85.8 | 95.8 | 89.5 | 84.8 |

## Jurema-7B.
Targeting the Brazilian legal domain, Jurema-7B (jurema_7b_2025) fine-tunes Qwen2.5-7B-Instruct on a synthetic question-answer dataset generated from high-quality legal documents. The model’s specialization yields substantial gains on domain-specific tasks. Jurema-7B is released under the Apache 2.0 license for research use, but no accompanying academic publication provides training details.

