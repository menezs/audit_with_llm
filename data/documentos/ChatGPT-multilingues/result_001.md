## 2.1 Language Specialization
Several recent studies have focused on developing specialized language models for Portuguese at varying scales [Souza et al.,, 2020; Santos et al.,, 2024; Rodrigues et al.,, 2023; Lopes et al.,, 2024]. The Sabia models (7B and 65B) are based on Llama 7B and 65B, respectively, and are further trained on 10 billion tokens from ClueWeb-A, resulting in substantial performance gains.

## 2.1 Language Specialization
Tucano Corrêa et al., [2024] introduces models with up to 2.4 billion parameters, leveraging Gigaverbo, a mixture of datasets refined using custom classifiers. This work presents Curió 1.1B, a model trained on 120 billion unique tokens. Curió operates at a scale comparable to Tucano but is initialized from TinyLlama 1T [Zhang et al.,, 2024] rather than being trained from scratch.

## 2.4 Continued Pretraining
This approach has gained popularity, being employed in specializing models in code [Roziere et al.,, 2023], medicine [Labrak et al.,, 2024; Chen et al.,, 2023] and law [Colombo et al.,, 2024; Wu et al.,, 2023].

Such specialization also occurs at language level. In special in the Portuguese context, Sabiá [Pires et al.,, 2023] showed that is possible to have considerable gains with a fraction of the computational resources using such strategy.

## 2 Related Work
In our previous work with Tucano, we presented a detailed timeline of large language model development in Portuguese (correa2025tucanoadvancingneuraltext), highlighting key milestones and models that have advanced NLP in the language up to 2024.111A timeline of releases and publications is available in github.com/Nkluge-correa/Tucano/blob/main/img/timeline.pdf. In 2025, substantial progress was made in both Portuguese-specific and multilingual language model development.

## 1 Overview
In Portuguese, for example, although recent years have seen growing interest in language-specific modeling (silva2025evaluationaiethicstools; Cruz-Castaneda_Amadeus_2025), only a small number of models have been developed and released in a fully open manner. Most high-performing systems remain closed-source or provide limited transparency regarding data, training procedures, and evaluation (abonizio2025sabia3technicalreport; gaia-gemma-3-4b-2025; jurema_7b_2025).

## 4.4 Training from Scratch x Continued Pretraining
| Model | Starting | Tokens | Poeta | Training | 
|---|---|---|---|---|
| Weights | Trained | (NPM) | Dataset | |
| Curió 1.1B | TinyLlama 1T | 1T EN + 120B PT | 27.1 | ClassiCC-PT (1 epoch) | 
| Ours ( from scratch) | Scratch | 120B PT | 11.7 | ClassiCC-PT (1 epoch) | 
| Ours ( from scratch) | Scratch | 240B PT | 14.9 | ClassiCC-PT (2 epoch) | 
| Tucano 1.1B | Scratch | 250B PT | 14.9 | Gigaverbo (1.5 epochs) | 
| TinyLlama 1T | Scratch | 1T EN | 17.4 | SlimPajama - 1T tokens |

## Curió.
The Curió family (almeida2025buildinghighqualitydatasetsportuguese) represents a continued pretraining approach that adapts English LLaMA models (TinyLLaMA-1T and LLaMA-2-7B) to Portuguese. Curió-1B and Curió-7B are trained on approximately 150 billion tokens drawn primarily from the ClassiCC-PT corpus, leveraging cross-lingual transfer to inherit structural knowledge from their English base models.

## 5 Conclusions
Lastly, we demonstrated the importance of localized data. Both Curió-1.1B and TinyLlama 2T started from the same base model (TinyLlama 1T), but followed different training paths: Curió-1.1B was further pretrained on 100 billion Portuguese tokens, while TinyLlama 2T continued training on 1 trillion English tokens. Curió-1.1B achieved significantly better results on Portuguese tasks, highlighting the value of language-specific pretraining.

## 4.4 Training from Scratch x Continued Pretraining
Our model, trained from scratch on 120 billion Portuguese tokens, achieves an NPM of 11.7. Doubling the training size by performing an additional epoch on the ClassiCC-PT dataset yields an extra 3.2 NPM points, bringing the total to 14.9. This score is comparable to that achieved by Tucano 1.1B [Corrêa et al.,, 2024], which is expected, as both models were trained on a similar number of Portuguese tokens, although using different datasets.

## References
- Achiam et al., [2023] Achiam, J., Adler, S., Agarwal, S., Ahmad, L., Akkaya, I., Aleman, F. L., Almeida, D., Altenschmidt, J., Altman, S., Anadkat, S., et al. (2023). GPT-4 Technical Report. arXiv preprint arXiv:2303.08774.
- Almeida et al., [2024] Almeida, T. S., Abonizio, H., Nogueira, R., and Pires, R. (2024). Sabiá-2: A New Generation of Portuguese Large Language Models. arXiv preprint arXiv:2403.09887, pages 1–21.

## Curió.
Meanwhile, Curió-Edu (almeida2025curioedu7bexaminingdata) focuses training on educational and STEM-filtered subsets of the corpus (roughly 20 billion tokens). Despite using only 10% of the data and 20% of the compute, Curió-Edu-7B reportedly outperforms the full-corpus Curió-7B on Portuguese benchmarks, highlighting the value of domain-focused curation. Both model families are openly released on Hugging Face under the ClassiCC-PT project.

## 4.4 Training from Scratch x Continued Pretraining
Regarding continued pretraining, Curió 1.1B, which starts from TinyLlama 1T, displays a significant advantage and achieves an impressive NPM of 27.1. This result suggests that leveraging existing models, even those trained primarily on English data, provides a stronger foundation for continued training in Portuguese than starting from scratch, even when using twice as many in-language tokens.

## 2.2 Multilingual Models with Portuguese Coverage
The multilingual frontier in 2025 is characterized by significant scale increases and architectural innovations that bring open-weight models (supporting Portuguese) closer to state-of-the-art performance across languages.

## 4.2 Evaluation Results
| Model | Tokens | Vocab Size | SF | PCW | Chars/Token | 
| Tucano2-0.6B-Base | 906,049 | 49,152 | 1.51 | 0.56 | 2.88 | 
| GlorIA-1.3B | 950,349 | 50,258 | 1.58 | 0.47 | 3.04 | 
| Llama-3.2-1B | 1,147,831 | 128,256 | 1.91 | 0.61 | 2.72 | 
| SmolLM3-3B-Base | 1,147,831 | 128,256 | 1.91 | 0.61 | 2.72 | 
| OLMo-2-0425-1B | 1,150,948 | 100,278 | 1.92 | 0.61 | 2.71 | 
| Qwen3-0.6B | 1,155,951 | 151,669 | 1.93 | 0.61 | 2.68 | 
| Curió-1.1b | 1,304,472 | 32,000 | 2.17 | 0.55 | 3.09 |

## E.3 Baseline Comparison
| Model | Param. | Tokens | NPM | ARC | Calame | Global PIQA | HellaSwag | Lambada | 
| GigaVerbo-v2 (Edu) | 1.5B | 46B | 39.31 | 32.80 | 57.90 | 82.00 | 44.90 | 37.70 | 
| Curió-1.1b | 1.1B | 1.15T | 39.16 | 30.40 | 59.20 | 75.00 | 49.50 | 46.70 | 
| GigaVerbo-v2 (Edu+Synth) | 1.5B | 46B | 37.49 | 34.40 | 57.90 | 75.00 | 46.00 | 39.00 | 
| Curió-edu-1b1 | 1.1B | 1.02T | 34.77 | 32.20 | 54.90 | 69.00 | 46.30 | 42.90 | 
| GigaVerbo-v2 (Synth) | 1.5B | 46B | 33.86 | 32.60 | 56.10 | 72.00 | 43.90 | 33.90 |

## 11 Conclusion
Our pretraining and continual pretraining strategies demonstrate that carefully curated, language-specific data pipelines and efficient tokenization can yield models that outperform or match multilingual baselines. In particular, Tucano2-qwen-3.7B-Instruct achieves the highest Knowledge & Reasoning score among all models in the 3–4B parameter range, while Tucano2-qwen-3.7B-Think produces chain-of-thought reasoning entirely in Portuguese, a capability largely absent from prior open Portuguese models.

## 3.1.2 From HTML to Text
In the result section, we will discuss the impact of each processing step. Our final dataset comprises 125 billion Portuguese tokens, comparable to other major open-source Portuguese corpora, such as mC4 [Xue,, 2020] (160 billion tokens), ClueWeb22-A [Overwijk et al.,, 2022], which contains approximately 100 billion tokens, and Gigaverbo [Corrêa et al.,, 2024], which contains 130 billion unique tokens.

## Key Observations.
- 
• 
On individual Easy Set evaluations (Table I.33), Tucano2-0.6B-Base achieves best-in-class performance on ARC Challenge, Calame, and Global PIQA, highlighting strengths in science reasoning, Portuguese language modeling, and physical commonsense. 
- •
- 
• 
Despite using significantly less compute than Curió-1.1B (which trained on 1 trillion tokens of pretraining and 150 billion tokens of continual pretraining), Tucano2-0.6B-Base achieves comparable overall performance.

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

## Benchmark Performance.
Notably, Tucano2-0.6B-Base surpasses other Portuguese models of comparable or larger size, including Curió-1.1B (39.16), Tucano-2b4 (33.55), and Curió-Edu-1B (34.77).

