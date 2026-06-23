## European Portuguese Benchmarks.
Evaluation benchmarks for pt-PT have been developed using a variety of approaches. Some benchmarks are derived via MT from English resources; for example, PORTULAN ExtraGLUE Osório et al. (2024) builds on the GLUE Wang et al. (2019) and SuperGLUE Wang et al. (2020), enabling Portuguese models to be evaluated on tasks originally designed for English. Other benchmarks are manually translated to preserve subtle linguistic distinctions.

## **1. Introduction**
In this paper, we contribute to enriching the set of benchmarks publicly available for Portuguese by relying on MT applied to tasks from the well-known GLUE (Wang et al., 2018) and SuperGLUE (Wang et al., 2019) benchmarks, which were originally developed for English. We discuss the issues encountered with our approach and provide versions of several tasks for European (pt-PT) and Brazilian (pt-BR) Portuguese, which altogether we named PORTULAN ExtraGLUE.

## 3.4 Data Ablation Study
These benchmarks were selected because they provide a good signal of model performance even at early training stages, allowing us to observe the impact of different data mixtures without requiring extensive training (see Section 5). We also include results from the Tucano models (correa2025tucanoadvancingneuraltext) for comparison, as they were trained on Portuguese data of a similar nature and provide multiple checkpoints at different training stages.

## **Bibliographical References**
- Junjie Hu, Sebastian Ruder, Aditya Siddhant, Graham Neubig, Orhan Firat, and Melvin Johnson. 2020. XTREME: A massively multilingual multitask benchmark for evaluating cross-lingual generalisation. In _Proceedings of the 37th International Conference on Machine Learning_ , volume 119 of _Proceedings of Machine Learning Research_ , pages 4411–4421. PMLR.

## 5.2 Signal Analysis
To quantify benchmark reliability, we evaluate SmolLM3-3b (bakouch2025smollm3), a 3-billion-parameter multilingual model trained on 11.5 trillion tokens—including Portuguese, albeit in a smaller and more diluted proportion—across multiple checkpoints from its training run. Following penedo2025fineweb2pipelinescale, we define three signal-quality metrics:

## **2. Related Work**
> 1For instance, treebank annotations (Nivre et al., 2020) are available, but do not comprise benchmarks _per se_ . 

several GLUE (Wang et al., 2018) and SuperGLUE (Wang et al., 2019) tasks. Similar efforts have been made for other languages (Shavrina et al., 2020; Žagar and Robnik-Šikonja, 2022).

## References
- GLUE: a multi-task benchmark and analysis platform for natural language understanding. External Links: 1804.07461, Link Cited by: §2.
- DHP benchmark: are llms good NLG evaluators?. In Findings of the ACL: NAACL 2025, Albuquerque USA, April 29 - May 4, 2025, pp. 8079–8094. External Links: Link, Document Cited by: §4.1.
- BLiMP: the benchmark of linguistic minimal pairs for english. External Links: 1912.00582, Link Cited by: §5.3.

## **Acknowledgements**
We contribute an open benchmark suite to support the development of the neural processing of Portuguese. In this initial version, this suite comprises 14 datasets for downstream tasks of various types, including single sentence tasks, similarity tasks, inference tasks, and reasoning tasks. To kick-start benchmarking for this language, these datasets were machine-translated from mainstream benchmarks in the literature and designated as PORTULAN ExtraGLUE.

## References
- PORTULAN ExtraGLUE datasets and models: kick-starting a benchmark for the neural processing of Portuguese. In Workshop on Building and Using Comparable Corpora (BUCC) @ LREC-COLING 2024, P. Zweigenbaum, R. Rapp, and S. Sharoff (Eds.), pp. 24–34. External Links: Link Cited by: §2.
- Broken words, broken performance: effect of tokenization on performance of llms. External Links: 2512.21933, Link Cited by: §3.2.4.

## **Abstract**
The resulting PORTULAN ExtraGLUE benchmark is a basis for research on Portuguese whose improvement can be pursued in future work. Similarly, the respective fine-tuned neural language models, developed with a low-rank adaptation approach, are made available as baselines that can stimulate future work on the neural processing of Portuguese. All datasets and models have been developed and are made available for two variants of Portuguese: European and Brazilian.

## **5.1 Setup**
As initial model benchmarks, we fine-tuned publicly-available pre-trained language models on the MASSIVE dataset and evaluated them on intent classification and slot filling. Our models of choice for this exercise were XLM-Roberta (XLM-R; Conneau et al. 2020) and mT5 (Xue et al., 2021).

## IFEval-PT.
We manually translate and adapt 300 samples from the IFEval dataset (zhou2023instructionfollowingevaluationlargelanguage) into Portuguese, preserving multi-instruction complexity. The benchmark assesses whether models adhere to explicit formatting and content instructions (e.g., “write at least 6 paragraphs with a title in all caps”). We report both strict and loose accuracy at the prompt and instruction levels.

## E.3 Baseline Comparison
Table E.9 presents a comparison of the ablation models with other relevant Portuguese and multilingual baselines. Models are ranked by Normalized Performance Metric (NPM) (Pires_2023) (see Section 5), computed as the average of normalized scores across all five benchmarks.

## **3. General Language Understanding Evaluation Benchmarks**
The General Language Understanding Evaluation (GLUE) tasks are meant to measure the progress toward general-purpose language understanding technologies for English. Both GLUE and SuperGLUE are aggregations of existing public datasets accompanied by a single-number performance metric and an analysis toolkit. The tasks included in these benchmarks can be grouped as follows[2] .

## Abstract
As Large Language Models (LLMs) expand across multilingual domains, evaluating their performance in under-represented languages becomes increasingly important. European Portuguese (pt-PT) is particularly affected, as existing training data and benchmarks are mainly in Brazilian Portuguese (pt-BR).

## **Bibliographical References**
- Alex Wang, Amanpreet Singh, Julian Michael, Felix Hill, Omer Levy, and Samuel Bowman. 2018. GLUE: A multi-task benchmark and analysis platform for natural language understanding. In _Proceedings of the 2018 EMNLP Workshop BlackboxNLP: Analyzing and Interpreting Neural Networks for NLP_ , pages 353–355, Brussels, Belgium. Association for Computational Linguistics.

## Think variants.
Despite these constraints, Tucano2-qwen-3.7B-Think surpasses both Qwen3-4B and SmolLM3-3B on knowledge-intensive benchmarks while reasoning entirely in Portuguese—demonstrating that Portuguese-native chain-of-thought reasoning is viable and competitive even under constrained budgets. Think variants underperform on instruction-following (IFEval-PT) and coding (HumanEval) benchmarks.

## 5.1 Motivation
To investigate this systematically, we analyze the widely used Portuguese evaluation suite developed by open-pt-llm-leaderboard, which includes nine benchmarks spanning exam-based question answering (ENEM, BLUEX, OAB), natural language inference (ASSIN2 RTE, FAQUAD NLI), semantic similarity (ASSIN2 STS), and classification (HateBR, PT Hate Speech, TweetSentBR). All benchmarks are implemented as generative tasks that require the model to produce free-form text responses.

## **4.4. Machine-translated tasks**
Table 1: PORTULAN ExtraGLUE datasets. For each task, we include the size of each partition, the number of tokens in each Portuguese variant, and results from the sample analysis in percentages (mt _e_ = machine translation errors, lab _e_ = corrupted labels, and low _q_ = low-quality translated samples). 

of the ReCoRD task on named entities and the issues encountered and described in Section 4.3, we abstain from translating this dataset as well.

## References
- Towards multilingual LLM evaluation for european languages. CoRR abs/2410.08928. External Links: Link, Document, 2410.08928 Cited by: §1.
- Holmes: a benchmark to assess the linguistic competence of language models. External Links: 2404.18923, Link Cited by: §5.3, §5.3.
- SuperGLUE: a stickier benchmark for general-purpose language understanding systems. External Links: 1905.00537, Link Cited by: §2.

