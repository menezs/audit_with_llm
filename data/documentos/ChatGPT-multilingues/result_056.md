## 1 Overview
In this work, we introduce Tucano 2, a new generation of open Portuguese LLMs that substantially extends our earlier efforts. We construct a large-scale, high-quality Portuguese corpus of approximately 320 billion tokens, enriched with educational and toxicity annotations and complemented by 9.3 billion synthetic tokens to mitigate domain gaps. To support data curation, we develop auxiliary datasets and train specialized annotation models for educational content, toxicity, and instruction quality.

## Global PIQA.
It does, however, highlight some shortcomings of our synthetic dataset that we aim to address in future iterations.

## 9.4.3 Long-Context Evaluation
We evaluated all post-trained models on RULER-PT at context lengths of 1,024, 2,048, and 4,096 tokens. Tucano2 models fall substantially behind Qwen3 counterparts across all lengths, with the gap widening at longer contexts (Table 7). We attribute this primarily to the absence of long-context reasoning and retrieval samples in our SFT and preference data—tasks such as multi-key KV retrieval and common word extraction require robust long-range attention that must be explicitly cultivated during training.

## 4.2 Evaluation Results
| Model | Tokens | Vocab Size | SF | PCW | Chars/Token | 
| Tucano2-0.6B-Base | 906,049 | 49,152 | 1.51 | 0.56 | 2.88 | 
| GlorIA-1.3B | 950,349 | 50,258 | 1.58 | 0.47 | 3.04 | 
| Llama-3.2-1B | 1,147,831 | 128,256 | 1.91 | 0.61 | 2.72 | 
| SmolLM3-3B-Base | 1,147,831 | 128,256 | 1.91 | 0.61 | 2.72 | 
| OLMo-2-0425-1B | 1,150,948 | 100,278 | 1.92 | 0.61 | 2.71 | 
| Qwen3-0.6B | 1,155,951 | 151,669 | 1.93 | 0.61 | 2.68 | 
| Curió-1.1b | 1,304,472 | 32,000 | 2.17 | 0.55 | 3.09 |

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

## Key Observations.
- 
• 
On individual Easy Set evaluations (Table I.33), Tucano2-0.6B-Base achieves best-in-class performance on ARC Challenge, Calame, and Global PIQA, highlighting strengths in science reasoning, Portuguese language modeling, and physical commonsense. 
- •
- 
• 
Despite using significantly less compute than Curió-1.1B (which trained on 1 trillion tokens of pretraining and 150 billion tokens of continual pretraining), Tucano2-0.6B-Base achieves comparable overall performance.

## 4.4 Training from Scratch x Continued Pretraining
Figure 6 illustrates the NPM during our from-scratch training. The gains are generally increasing but show high variance. Notably, around the 200 billion tokens mark, approaching the end of the two epochs, some checkpoints demonstrate performance comparable to Tucano 1.1B, a recent Portuguese LLM trained from scratch on 250 billion tokens using the Gigaverbo dataset.

## 11 Conclusion
In this work, we presented Tucano 2, a fully open suite of Portuguese large language models spanning 0.5B to 3.5B parameters, accompanied by the complete stack of artifacts required for reproducible development: large-scale pretraining corpora (GigaVerbo-v2, GigaVerbo-v2 Synth), annotation and filtering models, supervised fine-tuning and preference datasets (GigaVerbo-v2 SFT, GigaVerbo-v2 Preferences), a Portuguese evaluation suite, and all training recipes and code—released under permissive licenses.

## 3.2 GigaVerbo-v2: Construction
Synthetic data augmentation: There is a growing trend toward augmenting datasets with synthesized data. Works such as BeyondWeb (maini2025beyondweb) and Cosmopedia (allal2024cosmopedia) show that incorporating model-generated content can significantly enhance dataset quality.

## Benchmark Performance.
As expected, performance on the Hard Set—which requires 660B tokens to show meaningful improvement (Section 5)—remains close to random baselines. Nevertheless, when combining both Easy and Hard Set scores, Tucano2-0.6B-Base achieves a total average NPM of 20.64, outperforming Qwen2.5-0.5B (19.89), Curió-1.1B (19.23), Tucano-2b4 (17.88), and other Portuguese baselines (see Table 2 and Figure 4).

## 10.1 Democratizing Language Technology
Techniques like back-translation, paraphrasing, and leveraging synthetic data generation through controlled text generation can supplement limited datasets, though careful consideration must be given to cultural sensitivity and appropriateness during data generation. Ultimately, democratizing language technology hinges on developing MLLMs that are genuinely inclusive, capable of understanding and generating text across a wide spectrum of languages, regardless of their resource availability.

## 7.4 Training Recipe
Throughout all stages, we maintain a Portuguese-dominant mixture (63% overall) and supplement with high-quality English educational content (FineWeb-Edu (penedo2024finewebdatasetsdecantingweb), FineMath), synthetic data (Cosmopedia-v2 (allal2024cosmopedia), GigaVerbo-v2 Synth), and reasoning-focused datasets (OpenScience, Big Reasoning Traces, Math Meta Reasoning Filtered). The total training volume is approximately 408 billion tokens, distributed across 195,000 optimization steps.

## **6.1 Proposed Solutions**
This could involve estimating the number of websites or tokens required to achieve parity with high-resource languages in terms of LLM accuracy.

## D.1 Data Sources
Table D.5 lists the 15 seed datasets used to provide context and content variety for synthetic generation. Each seed dataset was selected to cover specific domains or generation tasks, including educational content, scientific articles, and legal text.

## Abstract
We present Tucano 2, a fully open suite of large language models (LLMs) with 0.5-3.7 billion parameters, designed to address certain gaps in open-source development for Portuguese LLMs.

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

## 3.3 GigaVerbo-v2-Synth: Synthetic Augmentation
To complement our web-sourced corpus, we generated a synthetic dataset named GigaVerbo-v2 Synth, inspired by approaches such as Cosmopedia (allal2024cosmopedia). The goal was to generate high-quality, diverse text data to fill gaps in domains where web data are scarce or of low quality.

## 11 Conclusion
Our pretraining and continual pretraining strategies demonstrate that carefully curated, language-specific data pipelines and efficient tokenization can yield models that outperform or match multilingual baselines. In particular, Tucano2-qwen-3.7B-Instruct achieves the highest Knowledge & Reasoning score among all models in the 3–4B parameter range, while Tucano2-qwen-3.7B-Think produces chain-of-thought reasoning entirely in Portuguese, a capability largely absent from prior open Portuguese models.

## Abstract
Following our previous works, we now extend our dataset, GigaVerbo-v2, to a new degree of quality and scale, while also introducing a new synthetic dataset, GigaVerbo-v2 Synth, aimed at filling missing gaps in GigaVerbo-v2, and two post-training datasets, GigaVerbo-v2 SFT and GigaVerbo-v2 Preferences, that allow Portuguese LLMs to be trained in domains like retrieval augmented generation, coding, tool use, chain-of-thought reasoning, and many other domains of interest.

## 8.1 Motivation
While our multi-stage training recipe for Tucano2-0.6B-Base yields strong Easy Set performance (Section 7), Hard Set capabilities—such as advanced reasoning and exam-based question answering—require training volumes exceeding 660B–1T tokens (Section 5), a scale difficult to achieve from scratch for low-resource languages under constrained compute budgets.

