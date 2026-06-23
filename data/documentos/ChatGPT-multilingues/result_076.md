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

## 4.2 Evaluation Results
| Model | Tokens | Vocab Size | SF | PCW | Chars/Token | 
| Tucano2-0.6B-Base | 906,049 | 49,152 | 1.51 | 0.56 | 2.88 | 
| GlorIA-1.3B | 950,349 | 50,258 | 1.58 | 0.47 | 3.04 | 
| Llama-3.2-1B | 1,147,831 | 128,256 | 1.91 | 0.61 | 2.72 | 
| SmolLM3-3B-Base | 1,147,831 | 128,256 | 1.91 | 0.61 | 2.72 | 
| OLMo-2-0425-1B | 1,150,948 | 100,278 | 1.92 | 0.61 | 2.71 | 
| Qwen3-0.6B | 1,155,951 | 151,669 | 1.93 | 0.61 | 2.68 | 
| Curió-1.1b | 1,304,472 | 32,000 | 2.17 | 0.55 | 3.09 |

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

## F.1 Evaluations on Portuguese-Only Text
| Model | Vocab Size | SF | PCW | Chars/Token | 
| Tucano2-0.6B-Base | 49,152 | 1.51 | 0.56 | 2.88 | 
| GlorIA-1.3B | 50,258 | 1.58 | 0.47 | 3.04 | 
| Llama-3.2-1B | 128,256 | 1.91 | 0.61 | 2.72 | 
| SmolLM3-3B-Base | 128,256 | 1.91 | 0.61 | 2.72 | 
| OLMo-2-0425-1B | 100,278 | 1.92 | 0.61 | 2.71 | 
| Qwen3-0.6B | 151,669 | 1.93 | 0.61 | 2.68 | 
| Curió-1.1b | 32,000 | 2.17 | 0.55 | 3.09 | 
| granite-3.3-2b-base | 49,152 | 2.29 | 0.63 | 2.52 |

## References
- Glória: A generative and open large language model for portuguese. In Proceedings of the 16th International Conference on Computational Processing of Portuguese, PROPOR 2024, Santiago de Compostela, Galicia/Spain, March 12-15, 2024, Volume 1, P. Gamallo, D. B. Claro, A. J. S. Teixeira, L. Real, M. García, H. G. Oliveira, and R. Amaro (Eds.), pp. 441–453. External Links: Link Cited by: §1, §2.

## 2.1 Language Specialization
Tucano Corrêa et al., [2024] introduces models with up to 2.4 billion parameters, leveraging Gigaverbo, a mixture of datasets refined using custom classifiers. This work presents Curió 1.1B, a model trained on 120 billion unique tokens. Curió operates at a scale comparable to Tucano but is initialized from TinyLlama 1T [Zhang et al.,, 2024] rather than being trained from scratch.

## 4.4 Training from Scratch x Continued Pretraining
| Model | Starting | Tokens | Poeta | Training | 
|---|---|---|---|---|
| Weights | Trained | (NPM) | Dataset | |
| Curió 1.1B | TinyLlama 1T | 1T EN + 120B PT | 27.1 | ClassiCC-PT (1 epoch) | 
| Ours ( from scratch) | Scratch | 120B PT | 11.7 | ClassiCC-PT (1 epoch) | 
| Ours ( from scratch) | Scratch | 240B PT | 14.9 | ClassiCC-PT (2 epoch) | 
| Tucano 1.1B | Scratch | 250B PT | 14.9 | Gigaverbo (1.5 epochs) | 
| TinyLlama 1T | Scratch | 1T EN | 17.4 | SlimPajama - 1T tokens |

## J.5 Performance vs. Compute
| Carvalho-pt-gl-1.3B | 1.3 | 26 | 5 | 31 | 2.03e+20 | 3.90e+19 | 2.42e+20 | 12.54 | 
| TeenyTinyLlama-460m | 0.46 | 6.2 | — | 6.2 | 1.71e+19 | — | 1.71e+19 | 11.18 | 
| Tucano-160m | 0.16 | 169 | — | 169 | 1.62e+20 | — | 1.62e+20 | 8.78 | 
| TeenyTinyLlama-160m | 0.16 | 6.2 | — | 6.2 | 5.95e+18 | — | 5.95e+18 | 7.71 | 
| GlorIA-1.3B | 1.3 | 35 | — | 35 | 2.73e+20 | — | 2.73e+20 | 5.92 |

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

## J.4.1 Easy Set
| TeenyTinyLlama-160m | 24.02 | 39.79 | 58 | 29.89 | 17.74 | 
| GlorIA-1.3B | 26.41 | 54.67 | 64 | 36.35 | 36.68 |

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

## **D.3 Hyperparameter sensitivity analysis**
|GPT2<br>_Base_<br>124M<br>FT<br>Goldfsh<br>DPSGD<br>DuoLearn|_34.429_<br>_0.002_<br>_0.014_<br>_0.010_<br>_0.002_<br>**12.729**<br>0.018<br>0.574<br>0.016<br>0.014<br>12.853<br>0.018<br>0.632<br>0.016<br>0.010<br>18.523<br>**0.004**<br>0.036<br>0.018<br>0.006<br>13.628<br>0.014<br>**0.010**<br>**0.014**<br>**0.004**|_29.442_<br>_0.018_<br>_0.002_<br>_0.022_<br>_0.006_<br>**21.861**<br>0.030<br>0.026<br>0.016<br>0.016<br>21.902<br>0.030<br>0.024<br>0.028<br>0.016<br>26.022<br>**0.018**<br>**0.004**<br>**

## E.3 Baseline Comparison
| Tucano-2b4 | 2.4B | 500B | 33.55 | 30.40 | 50.30 | 73.00 | 48.80 | 32.40 | 
| Tucano-1b1 | 1.1B | 250B | 29.12 | 30.10 | 48.90 | 68.00 | 44.10 | 28.40 | 
| Llama-3.2-1B (9T) | 1.0B | 9T | 28.32 | 31.70 | 50.00 | 55.00 | 45.30 | 45.60 | 
| GigaVerbo-v2 (Non-Edu) | 1.5B | 46B | 28.05 | 25.60 | 56.50 | 65.00 | 38.30 | 35.20 | 
| GlorIA-1.3B (35B) | 1.3B | 35B | 27.27 | 26.40 | 54.70 | 64.00 | 36.40 | 36.70 | 
| Carvalho_pt-gl-1.3B | 1.3B | 31B | 26.75 | 27.00 | 53.40 | 63.00 | 38.50 | 33.60 |

## J.3 Data Mixture
| Dataset | 0.5B | 1.5B | 3.7B | 
| GigaVerbo-v2 (subset 3) | — | 12B (1) | — | 
| GigaVerbo-v2 (subset 4) | 28B (1) | 28B (2) | 28B (1) | 
| GigaVerbo-v2 (subset 5) | 0.1B (1) | 0.1B (2) | 0.1B (2) | 
| Total Web Text | 28.1B | 68.2B | 28.2B | 
| GigaVerbo-v2 Synth | 10B (2) | 10B (3) | 10B (2) | 
| Total Synthetic | 20B | 30B | 20B | 
| Web : Synthetic | 60 : 40 | 70 : 30 | 60 : 40 |

## References
- Gemma 2: improving open language models at a practical size. CoRR abs/2408.00118. External Links: Link, Document, 2408.00118 Cited by: Table 3.
- Advancing generative AI for portuguese with open decoder gervásio PT. CoRR abs/2402.18766. External Links: Link, Document, 2402.18766 Cited by: Table 3.
- Large language models lack understanding of character composition of words. External Links: 2405.11357, Link Cited by: §3.2.4, §5.3, §5.3.

## **D.3 Hyperparameter sensitivity analysis**
|Llama-2<br>_Base_<br>7B<br>FT<br>Goldfsh<br>DPSGD<br>DuoLearn|_7.014_<br>_0.006_<br>_0.016_<br>_0.016_<br>_0.010_<br>**3.830**<br>0.028<br>0.170<br>0.030<br>0.028<br>3.839<br>0.028<br>0.198<br>0.028<br>0.028<br>4.490<br>**0.006**<br>0.014<br>**0.020**<br>**0.010**<br>4.006<br>0.010<br>**0.002**<br>0.028<br>0.012|_9.364_<br>_0.006_<br>_0.006_<br>_0.024_<br>_0.006_<br>**6.261**<br>0.002<br>0.018<br>0.002<br>0.002<br>6.280<br>0.002<br>0.018<br>0.002<br>0.006<br>6.777<br>0.008<br>0.026<br>0.016<br>0.010<br>

## References
- Colombo et al., [2024] Colombo, P., Pires, T. P., Boudiaf, M., Culver, D., Melo, R., Corro, C., Martins, A. F., Esposito, F., Raposo, V. L., Morgado, S., et al. (2024). SaulLM-7B: A Pioneering Large Language Model for Law. arXiv preprint arXiv:2403.03883, pages 1–13.
- Corrêa et al., [2024] Corrêa, N. K., Sen, A., Falk, S., and Fatimah, S. (2024). Tucano: Advancing Neural Text Generation for Portuguese. arXiv preprint arXiv:2411.07854, pages 1–34.

## **5.1 Experiment Settings**
|GPT2<br>_Base_<br>124M<br>FT<br>Goldfsh<br>DPSGD<br>DuoLearn|_34.429_<br>_0.473_<br>_0.513_<br>_0.446_<br>_0.497_<br>**12.729**<br>0.577<br>0.967<br>0.489<br>0.544<br>12.853<br>0.565<br>0.954<br>0.486<br>0.537<br>18.523<br>0.463<br>0.536<br>**0.448**<br>0.491<br>13.628<br>**0.454**<br>**0.463**<br>0.470<br>**0.485**|_29.442_<br>_0.505_<br>_0.498_<br>_0.520_<br>_0.500_<br>**21.861**<br>0.607<br>0.855<br>0.549<br>0.569<br>21.902<br>0.608<br>0.855<br>0.547<br>0.570<br>26.022<br>0.507<br>0.513<br>**0.521**<br>

## Model Selection.
| Gemma 2-9B Rivière et al. (2024) | 41.1 | 40.8 | 35.5 | 78.5 | 22.8 | 44.8 | 48.5 | 41.3 | 16.8 | ||||||||||
| Gemma 3-12B Team (2025b) | 51.1 | 52.8 | 41.5 | 85.5 | 34.3 | 58.0 | 56.8 | 50.8 | 29.5 | ||||||||||
| Close source models | |||||||||||||||||||
| GPT-5 OpenAI (2025) | 91.0 | 98.3 | 88.3 | 98.5 | 91.5 | 78.3 | 98.5 | 88.8 | 86.3 | ||||||||||
| Gemini 2.5-Pro Team (2025a) | 90.1 | 96.5 | 85.3 | 98.0 | 85.3 | 85.8 | 95.8 | 89.5 | 84.8 |

