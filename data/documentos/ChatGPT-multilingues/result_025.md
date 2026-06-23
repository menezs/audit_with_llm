## 1 Overview
The first iteration of the Tucano series demonstrated highly promising results, with natively pretrained models outperforming—or matching—the performance of multilingual models of comparable size that were trained with substantially larger computational budgets and far broader multilingual corpora.

## 2.2 Pretraining Corpus
Data quality is a driving factor in the quality of machine learning models in general. Large language models are no different: they are typically trained on massive corpora that include documents of varying quality, which are naturally hard to clean and handle.

## 1 Overview
In this work, we introduce Tucano 2, a new generation of open Portuguese LLMs that substantially extends our earlier efforts. We construct a large-scale, high-quality Portuguese corpus of approximately 320 billion tokens, enriched with educational and toxicity annotations and complemented by 9.3 billion synthetic tokens to mitigate domain gaps. To support data curation, we develop auxiliary datasets and train specialized annotation models for educational content, toxicity, and instruction quality.

## 1 Overview
- 
• 
Large-scale Portuguese corpus. A 320B-token cleaned corpus with rich educational and toxicity annotations (GigaVerbo-v2), plus 9.3B synthetic tokens for domain coverage (GigaVerbo-v2 Synth). 
- 
• 
Annotation and filtering models. Educational, toxicity, and instruction-quality classifiers trained from new auxiliary datasets and released for community use. 
- 
•

## 3.2.4 Quality Annotation via LLM Judges
The best-performing models achieved competitive results: BERTimbau-large-cased obtained a macro F1 score of 0.57 on the 5-class educational quality task (0.79 F1 when binarized), while BERTabaporu-large-uncased achieved a macro F1 score of 0.60 on the 5-class toxicity task (0.70 F1 when binarized). These results are comparable to those reported by penedo2024finewebdatasetsdecantingweb and almeida2025buildinghighqualitydatasetsportuguese for similar filtering tasks in English and Portuguese, respectively.

## Abstract
Abstract. The performance of large language models (LLMs) is deeply influenced by the quality and composition of their training data. While much of the existing work has centered on English, there remains a gap in understanding how to construct effective training corpora for other languages. We explore scalable methods for building web-based corpora for LLMs. We apply them to build a new 120B token corpus in Portuguese that achieves competitive results to an industrial-grade corpus.

## Benchmark Performance.
Notably, Tucano2-0.6B-Base surpasses other Portuguese models of comparable or larger size, including Curió-1.1B (39.16), Tucano-2b4 (33.55), and Curió-Edu-1B (34.77).

## 11 Conclusion
Our pretraining and continual pretraining strategies demonstrate that carefully curated, language-specific data pipelines and efficient tokenization can yield models that outperform or match multilingual baselines. In particular, Tucano2-qwen-3.7B-Instruct achieves the highest Knowledge & Reasoning score among all models in the 3–4B parameter range, while Tucano2-qwen-3.7B-Think produces chain-of-thought reasoning entirely in Portuguese, a capability largely absent from prior open Portuguese models.

## 3.1.4 Filtering: Neural Network-Based Selection
for training a language model in Portuguese’., our classifiers focus on more specific objectives, such as measuring the presence of STEM-related content. We opted for these more niche objectives (STEM, educational, and toxic content) based on our preliminary tests, which indicated that broader objectives, such as evaluating overall quality of a document, can lead to inconsistencies in LLM annotation, given that the concept of “text quality” is inherently ambiguous without further specification.

## 1 Introduction
The success of large language models (LLMs) largely depends on the data they are trained on. These models are built on massive collections of text, primarily sourced from the web, and their capabilities are shaped by the quality and quantity of this data [Liu et al.,, 2024; Dubey et al.,, 2024; Penedo et al., 2024a, ]. As LLMs scale in size and complexity, selecting and curating training data has emerged as a central challenge [Penedo et al., 2024a, ; Penedo et al.,, 2023; Kreutzer et al.,, 2022].

## 8.5 Results
At the largest scale, Tucano2-qwen-3.7B-Base achieves the highest total average NPM (59.21), surpassing both Qwen3-4B-Base (57.86) and even Qwen2.5-7B (57.97), a model with nearly twice the parameters. At the 1.5B scale, Tucano2-qwen-1.5B-Base (NPM: 47.90) improves by +3.42 points over Qwen3-1.7B-Base (44.48) and substantially outperforms domain-adapted models of comparable or larger size, such as Curió-7B (42.79) and Curió-Edu-7B (45.66).

## 11 Conclusion
In this work, we presented Tucano 2, a fully open suite of Portuguese large language models spanning 0.5B to 3.5B parameters, accompanied by the complete stack of artifacts required for reproducible development: large-scale pretraining corpora (GigaVerbo-v2, GigaVerbo-v2 Synth), annotation and filtering models, supervised fine-tuning and preference datasets (GigaVerbo-v2 SFT, GigaVerbo-v2 Preferences), a Portuguese evaluation suite, and all training recipes and code—released under permissive licenses.

## 1 Introduction
- 
•
We introduce ClassiCC-PT, a large web corpus in Portuguese with 120B tokens. We demonstrate that our dataset is competitive with other industry-grade corpora of the same size [Overwijk et al.,, 2022]. 
- 
•
We analyze how various data processing techniques and selection strategies influence the performance of large language models (LLMs) during continued pretraining. 
- 
•

## 2 Related Work
In our previous work with Tucano, we presented a detailed timeline of large language model development in Portuguese (correa2025tucanoadvancingneuraltext), highlighting key milestones and models that have advanced NLP in the language up to 2024.111A timeline of releases and publications is available in github.com/Nkluge-correa/Tucano/blob/main/img/timeline.pdf. In 2025, substantial progress was made in both Portuguese-specific and multilingual language model development.

## 3.4 Data Ablation Study
These benchmarks were selected because they provide a good signal of model performance even at early training stages, allowing us to observe the impact of different data mixtures without requiring extensive training (see Section 5). We also include results from the Tucano models (correa2025tucanoadvancingneuraltext) for comparison, as they were trained on Portuguese data of a similar nature and provide multiple checkpoints at different training stages.

## 5.1 Baseline Language Models
We evaluate multilingual instruction-tuned LLMs with 7B–12B parameters, including fully open-source and open-weight models from major families (e.g., OLMo, Mistral, Gemma, Qwen, and LLaMA). Models were selected based on strong reported Portuguese and multilingual performance, public availability, and architectural diversity, while controlling for model scale to enable fair comparison.

## Abstract
As Large Language Models (LLMs) expand across multilingual domains, evaluating their performance in under-represented languages becomes increasingly important. European Portuguese (pt-PT) is particularly affected, as existing training data and benchmarks are mainly in Brazilian Portuguese (pt-BR).

## 1 Overview
Our models achieve strong gains over prior open Portuguese baselines and outperform similarly sized multilingual models across multiple Portuguese benchmarks. Finally, we release a comprehensive evaluation harness for Portuguese that supports assessment at both early and late training stages, including long-context settings.

In summary, our main contributions are:

## **2 Related Work**
size of language models (mBERT (Devlin, 2018), RoBERTa (Liu et al., 2019b), XLM (Lample and Conneau, 2019), XLM-R (Conneau et al., 2020), mBART (Liu et al., 2020), MARGE (Lewis et al., 2020), and mT5 (Xue et al., 2021) pre-trained on massively multilingual corpora have allowed for significant improvements in supporting them. However, the creation of evaluation datasets for specific tasks has not kept pace.

## 1 Introduction
Large Language Models (LLMs) have achieved remarkable success across various natural language processing tasks, largely driven by vast amounts of high-quality English data Anil et al. (2023); Achiam et al. (2023); Bercovich et al. (2025). However, a significant performance disparity persists when these models are applied to non-English languages, especially those designated as low-resource Joshi et al. (2020); Jadhav et al. (2024).

