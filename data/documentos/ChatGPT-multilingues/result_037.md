## 1 Introduction
We show that substantial performance gains can be achieved through continual pretraining in a new language (Portuguese), even when starting from a base model originally trained exclusively in another language (English).

## 8.1 Motivation
Continual pretraining offers a pragmatic alternative: by adapting strong multilingual base models to the target domain, one can leverage the rich representations already learned during large-scale pretraining while focusing adaptation effort on Portuguese (ke2023continualpretraininglanguagemodels).

## 7.6 Toward Continual Pretraining
To bridge this capability gap, continual pretraining—adapting larger multilingual base models to Portuguese using our curated datasets—represents a promising direction for future work. This approach has been extensively explored in the Portuguese NLP literature (Pires_2023; almeida2024sabia2newgenerationportuguese; almeida2025buildinghighqualitydatasetsportuguese), though with varying degrees of success.

## Abstract
We show that adapting a model to the target language leads to performance improvements, reinforcing the importance of high-quality, language-specific data. While our case study focuses on Portuguese, our methods are applicable to other languages, offering insights for multilingual LLM development.

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
No futuro, “iremos explorar outros métodos de aprendizagem por reforço e desenvolveremos novas combinações de dados de treino para melhorar as capacidades de raciocínio no PT-PT”. Ou seja, na prática estes resultados** indicam que o Amália está a tornar-se fiável como assistente em português europeu.**

## 7.6 Toward Continual Pretraining
While models like Sabiá and Curió have reported significant performance gains, other efforts have shown only modest improvements or even performance degradation on certain tasks (cruzcastaneda2025amadeusverbotechnicalreportpowerful; gaia-gemma-3-4b-2025). These mixed results suggest that continual pretraining is not guaranteed to succeed when applied naively, and that careful design of data mixtures, learning rate schedules, and training duration is critical for effective adaptation.

## Abstract
As Large Language Models (LLMs) expand across multilingual domains, evaluating their performance in under-represented languages becomes increasingly important. European Portuguese (pt-PT) is particularly affected, as existing training data and benchmarks are mainly in Brazilian Portuguese (pt-BR).

## 9 Post-Training
After developing our base models, we proceed to the post-training phase, which comprises two stages: Supervised Fine-Tuning (SFT) and Preference Optimization (PO). SFT enhances instruction-following capabilities by fine-tuning on a large, diverse set of instruction-response pairs in Portuguese. PO further refines alignment by explicitly capturing both quality-focused (helpfulness and reasoning) and safety-focused (refusal and risk mitigation) signals.

## 4.2.2 ClassiCC Classifiers
Table 3 compares the original FineWeb-Edu classifier and ClassiCC-PT-Edu when scoring Portuguese documents. The FineWeb-Edu classifier does not perform well in Portuguese, which is expected since it was trained only in English. In practice, the classifier scores are typically used to distinguish “good” and “bad” documents by applying a threshold and retaining only documents with scores above this threshold.

## **4.4. Machine-translated tasks**
> 8Portuguese native speakers and fluent in English. 

28 

|**Hyper-parameter**|**Value**|**5.2.**<br>**Results**|
|---|---|---|
|r<br>alpha<br>dropout<br>batch size<br>learningrate<br>weight decay|8<br>32<br>0_._05<br>8<br>2_×_10_−_5<br>0_._05|The fne-tuning r<br>these models a<br>regarding these<br>Comparing th<br>variants (pt-PT <br>pt-BRvarianta|

## **Abstract**
The resulting PORTULAN ExtraGLUE benchmark is a basis for research on Portuguese whose improvement can be pursued in future work. Similarly, the respective fine-tuned neural language models, developed with a low-rank adaptation approach, are made available as baselines that can stimulate future work on the neural processing of Portuguese. All datasets and models have been developed and are made available for two variants of Portuguese: European and Brazilian.

## Multilingual Instruction Tuning
Furthermore, assuming multilingual instruction data is available, several studies explore key factors to promote cross-lingual transfer, such as the number of languages and the volume of instruction data. Comparing multilingual and monolingual instruction tuning, Shaham et al. (2024b) found that replacing even a small number of monolingual (English) training samples (as few as 40) with multilingual ones significantly improves performance on these languages.

## 3.1.4 Filtering: Neural Network-Based Selection
We tested the classifier developed by Penedo et al., 2024a in our test set of Portuguese documents, and observed a significantly inferior performance in Portuguese compared to its results in English. This discrepancy is expected, as the classifier is a small model trained exclusively on English data. Consequently, this motivated us to develop our version of the classifier tailored to Portuguese.

## 4.4 Training from Scratch x Continued Pretraining
Regarding continued pretraining, Curió 1.1B, which starts from TinyLlama 1T, displays a significant advantage and achieves an impressive NPM of 27.1. This result suggests that leveraging existing models, even those trained primarily on English data, provides a stronger foundation for continued training in Portuguese than starting from scratch, even when using twice as many in-language tokens.

## 6 Multilingual Tuning
We will also discuss specific tuning methods used to enhance particular multilingual capabilities.

## **5. Albertina LoRA Models**
We train and make available a set of fine-tuned lowrank adaptations of Albertina-based language models. For several PORTULAN ExtraGLUE datasets, we fine-tune a 1.5B Albertina language model for two Portuguese variants, European (pt-PT) and Brazilian (pt-BR). The resulting models are a practical validation for the created datasets.

## **1. Introduction**
As a way of their practical validation, for most tasks, we include experimental evaluation of different Portuguese language models fine-tuned with the respective datasets. Hence, for many of them, these will be the first models to address that task in Portuguese, and we thus contribute the first baselines for them. To that end, we resort to the encoder Albertina language model (Rodrigues et al., 2023) and the low-rank adaptation approach (Hu et al., 2022).

## European Portuguese Benchmarks.
While translation enables rapid expansion of benchmarks across languages, many linguistic phenomena do not transfer cleanly, potentially compromising evaluation validity. This limitation has motivated the creation of resources designed natively in Portuguese. ALBA addresses this challenge by covering multiple linguistic dimensions and being developed entirely in pt-PT from the outset.

## 1 Introduction
Given the high computational cost of training LLMs from scratch, our approach in this work emphasizes continual pretraining from open-weight models. We study how different data selection methods and preprocessing strategies influence performance when transitioning a model extensively trained in English [Zhang et al.,, 2024] to a new language like Portuguese. This setup enables us to evaluate the effects of data quality on model adaptation [Gogoulou et al.,, 2024].

Our main contributions are as follows:

## Abstract
Abstract. The performance of large language models (LLMs) is deeply influenced by the quality and composition of their training data. While much of the existing work has centered on English, there remains a gap in understanding how to construct effective training corpora for other languages. We explore scalable methods for building web-based corpora for LLMs. We apply them to build a new 120B token corpus in Portuguese that achieves competitive results to an industrial-grade corpus.

