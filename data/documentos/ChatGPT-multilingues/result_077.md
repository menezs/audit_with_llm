## 2.2 Pretraining Corpus
Gigaverbo [Corrêa et al.,, 2024] is a recent large Portuguese corpus with more than 100M documents; it aggregates multiple Portuguese subsets from previously existing datasets and then further filters documents using a general-purpose quality classifier developed by Gigaverbo authors. The corpus was used in the train of the Tucano models, Portuguese LLMs up to 2.4B parameters trained from scratch.

## 3 Pretraining Data
A high-quality pretraining corpus is foundational to effective language model development. In our prior work with Tucano, we introduced GigaVerbo, a large-scale Portuguese text corpus comprising over 200 billion tokens across 145 million documents (correa2025tucanoadvancingneuraltext).

## 1 Overview
- 
• 
Large-scale Portuguese corpus. A 320B-token cleaned corpus with rich educational and toxicity annotations (GigaVerbo-v2), plus 9.3B synthetic tokens for domain coverage (GigaVerbo-v2 Synth). 
- 
• 
Annotation and filtering models. Educational, toxicity, and instruction-quality classifiers trained from new auxiliary datasets and released for community use. 
- 
•

## Abstract
We present Tucano 2, a fully open suite of large language models (LLMs) with 0.5-3.7 billion parameters, designed to address certain gaps in open-source development for Portuguese LLMs.

## 2.1 Language Specialization
Tucano Corrêa et al., [2024] introduces models with up to 2.4 billion parameters, leveraging Gigaverbo, a mixture of datasets refined using custom classifiers. This work presents Curió 1.1B, a model trained on 120 billion unique tokens. Curió operates at a scale comparable to Tucano but is initialized from TinyLlama 1T [Zhang et al.,, 2024] rather than being trained from scratch.

## 1 Overview
In this work, we introduce Tucano 2, a new generation of open Portuguese LLMs that substantially extends our earlier efforts. We construct a large-scale, high-quality Portuguese corpus of approximately 320 billion tokens, enriched with educational and toxicity annotations and complemented by 9.3 billion synthetic tokens to mitigate domain gaps. To support data curation, we develop auxiliary datasets and train specialized annotation models for educational content, toxicity, and instruction quality.

## 11 Conclusion
In this work, we presented Tucano 2, a fully open suite of Portuguese large language models spanning 0.5B to 3.5B parameters, accompanied by the complete stack of artifacts required for reproducible development: large-scale pretraining corpora (GigaVerbo-v2, GigaVerbo-v2 Synth), annotation and filtering models, supervised fine-tuning and preference datasets (GigaVerbo-v2 SFT, GigaVerbo-v2 Preferences), a Portuguese evaluation suite, and all training recipes and code—released under permissive licenses.

## 5.1 Baseline Language Models
We evaluate multilingual instruction-tuned LLMs with 7B–12B parameters, including fully open-source and open-weight models from major families (e.g., OLMo, Mistral, Gemma, Qwen, and LLaMA). Models were selected based on strong reported Portuguese and multilingual performance, public availability, and architectural diversity, while controlling for model scale to enable fair comparison.

## **4.4. Machine-translated tasks**
> 8Portuguese native speakers and fluent in English. 

28 

|**Hyper-parameter**|**Value**|**5.2.**<br>**Results**|
|---|---|---|
|r<br>alpha<br>dropout<br>batch size<br>learningrate<br>weight decay|8<br>32<br>0_._05<br>8<br>2_×_10_−_5<br>0_._05|The fne-tuning r<br>these models a<br>regarding these<br>Comparing th<br>variants (pt-PT <br>pt-BRvarianta|

## 1 Introduction
- 
•
We introduce ClassiCC-PT, a large web corpus in Portuguese with 120B tokens. We demonstrate that our dataset is competitive with other industry-grade corpora of the same size [Overwijk et al.,, 2022]. 
- 
•
We analyze how various data processing techniques and selection strategies influence the performance of large language models (LLMs) during continued pretraining. 
- 
•

## Abstract
Abstract. The performance of large language models (LLMs) is deeply influenced by the quality and composition of their training data. While much of the existing work has centered on English, there remains a gap in understanding how to construct effective training corpora for other languages. We explore scalable methods for building web-based corpora for LLMs. We apply them to build a new 120B token corpus in Portuguese that achieves competitive results to an industrial-grade corpus.

## 5.2 Signal Analysis
To quantify benchmark reliability, we evaluate SmolLM3-3b (bakouch2025smollm3), a 3-billion-parameter multilingual model trained on 11.5 trillion tokens—including Portuguese, albeit in a smaller and more diluted proportion—across multiple checkpoints from its training run. Following penedo2025fineweb2pipelinescale, we define three signal-quality metrics:

## References
- Gemma 2: improving open language models at a practical size. CoRR abs/2408.00118. External Links: Link, Document, 2408.00118 Cited by: Table 3.
- Advancing generative AI for portuguese with open decoder gervásio PT. CoRR abs/2402.18766. External Links: Link, Document, 2402.18766 Cited by: Table 3.
- Large language models lack understanding of character composition of words. External Links: 2405.11357, Link Cited by: §3.2.4, §5.3, §5.3.

## 4.4 Training from Scratch x Continued Pretraining
| Model | Starting | Tokens | Poeta | Training | 
|---|---|---|---|---|
| Weights | Trained | (NPM) | Dataset | |
| Curió 1.1B | TinyLlama 1T | 1T EN + 120B PT | 27.1 | ClassiCC-PT (1 epoch) | 
| Ours ( from scratch) | Scratch | 120B PT | 11.7 | ClassiCC-PT (1 epoch) | 
| Ours ( from scratch) | Scratch | 240B PT | 14.9 | ClassiCC-PT (2 epoch) | 
| Tucano 1.1B | Scratch | 250B PT | 14.9 | Gigaverbo (1.5 epochs) | 
| TinyLlama 1T | Scratch | 1T EN | 17.4 | SlimPajama - 1T tokens |

## Released Assets
Base Models

 Polygl0t/Tucano2-0.6B-Base 

 Polygl0t/Tucano2-qwen-0.5B-Base 

 Polygl0t/Tucano2-qwen-1.5B-Base 

 Polygl0t/Tucano2-qwen-3.7B-Base 

Instruct Models

 Polygl0t/Tucano2-qwen-0.5B-Instruct 

 Polygl0t/Tucano2-qwen-1.5B-Instruct 

 Polygl0t/Tucano2-qwen-3.7B-Instruct 

Reasoning Models

 Polygl0t/Tucano2-qwen-0.5B-Think 

 Polygl0t/Tucano2-qwen-1.5B-Think 

 Polygl0t/Tucano2-qwen-3.7B-Think 

Auxiliary Models

 Polygl0t/portuguese-bertimbau-edu-classifier

## Abstract
As Large Language Models (LLMs) expand across multilingual domains, evaluating their performance in under-represented languages becomes increasingly important. European Portuguese (pt-PT) is particularly affected, as existing training data and benchmarks are mainly in Brazilian Portuguese (pt-BR).

## 4.4 Training from Scratch x Continued Pretraining
Figure 6 illustrates the NPM during our from-scratch training. The gains are generally increasing but show high variance. Notably, around the 200 billion tokens mark, approaching the end of the two epochs, some checkpoints demonstrate performance comparable to Tucano 1.1B, a recent Portuguese LLM trained from scratch on 250 billion tokens using the Gigaverbo dataset.

## 11 Conclusion
Our pretraining and continual pretraining strategies demonstrate that carefully curated, language-specific data pipelines and efficient tokenization can yield models that outperform or match multilingual baselines. In particular, Tucano2-qwen-3.7B-Instruct achieves the highest Knowledge & Reasoning score among all models in the 3–4B parameter range, while Tucano2-qwen-3.7B-Think produces chain-of-thought reasoning entirely in Portuguese, a capability largely absent from prior open Portuguese models.

## 2 Related Work
In our previous work with Tucano, we presented a detailed timeline of large language model development in Portuguese (correa2025tucanoadvancingneuraltext), highlighting key milestones and models that have advanced NLP in the language up to 2024.111A timeline of releases and publications is available in github.com/Nkluge-correa/Tucano/blob/main/img/timeline.pdf. In 2025, substantial progress was made in both Portuguese-specific and multilingual language model development.

## References
- BRoverbs – measuring how much llms understand portuguese proverbs. External Links: 2509.08960, Link Cited by: §2.
- Apertus: democratizing open and compliant llms for global language environments. CoRR abs/2509.14233. External Links: Link, Document, 2509.14233 Cited by: Table 3.
- Language models are few-shot learners. In NeurIPS 2020, December 6-12, 2020, virtual, External Links: Link Cited by: §4.1.

