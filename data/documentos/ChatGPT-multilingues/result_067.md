## References
- Towards multilingual LLM evaluation for european languages. CoRR abs/2410.08928. External Links: Link, Document, 2410.08928 Cited by: §1.
- Holmes: a benchmark to assess the linguistic competence of language models. External Links: 2404.18923, Link Cited by: §5.3, §5.3.
- SuperGLUE: a stickier benchmark for general-purpose language understanding systems. External Links: 1905.00537, Link Cited by: §2.

## Abstract
As Large Language Models (LLMs) expand across multilingual domains, evaluating their performance in under-represented languages becomes increasingly important. European Portuguese (pt-PT) is particularly affected, as existing training data and benchmarks are mainly in Brazilian Portuguese (pt-BR).

## **1. Introduction**
In this paper, we contribute to enriching the set of benchmarks publicly available for Portuguese by relying on MT applied to tasks from the well-known GLUE (Wang et al., 2018) and SuperGLUE (Wang et al., 2019) benchmarks, which were originally developed for English. We discuss the issues encountered with our approach and provide versions of several tasks for European (pt-PT) and Brazilian (pt-BR) Portuguese, which altogether we named PORTULAN ExtraGLUE.

## References
- GLUE: a multi-task benchmark and analysis platform for natural language understanding. External Links: 1804.07461, Link Cited by: §2.
- DHP benchmark: are llms good NLG evaluators?. In Findings of the ACL: NAACL 2025, Albuquerque USA, April 29 - May 4, 2025, pp. 8079–8094. External Links: Link, Document Cited by: §4.1.
- BLiMP: the benchmark of linguistic minimal pairs for english. External Links: 1912.00582, Link Cited by: §5.3.

## 1 Overview
Portuguese evaluation suite. Benchmarks covering early- and late-stage training, including long-context evaluation. 
- 
• 
Fully open release. All datasets, models, training recipes, and evaluation code are publicly released under permissive licenses.

## G.4.3 RULER-PT
We adapted the RULER long-context benchmark (hsieh2024rulerwhatsrealcontext; kim2025rulermeasureallbenchmarking) to Portuguese, including needle-in-a-haystack (NIAH) retrieval tasks, variable tracking, and common word extraction across multiple context lengths (1K–128K tokens). Table G.22 describes each task.

## RULER-PT.
We adapt the RULER long-context benchmark (hsieh2024rulerwhatsrealcontext; kim2025rulermeasureallbenchmarking) to Portuguese, including needle-in-a-haystack (NIAH) retrieval tasks, variable tracking, and common word extraction across multiple context lengths (1K–128K tokens). We leverage Portuguese texts from the OneRuler repository (kim2025rulermeasureallbenchmarking) for NIAH tasks.

## European Portuguese Benchmarks.
Evaluation benchmarks for pt-PT have been developed using a variety of approaches. Some benchmarks are derived via MT from English resources; for example, PORTULAN ExtraGLUE Osório et al. (2024) builds on the GLUE Wang et al. (2019) and SuperGLUE Wang et al. (2020), enabling Portuguese models to be evaluated on tasks originally designed for English. Other benchmarks are manually translated to preserve subtle linguistic distinctions.

## 5.1 Motivation
To investigate this systematically, we analyze the widely used Portuguese evaluation suite developed by open-pt-llm-leaderboard, which includes nine benchmarks spanning exam-based question answering (ENEM, BLUEX, OAB), natural language inference (ASSIN2 RTE, FAQUAD NLI), semantic similarity (ASSIN2 STS), and classification (HateBR, PT Hate Speech, TweetSentBR). All benchmarks are implemented as generative tasks that require the model to produce free-form text responses.

## **2. Related Work**
> 1For instance, treebank annotations (Nivre et al., 2020) are available, but do not comprise benchmarks _per se_ . 

several GLUE (Wang et al., 2018) and SuperGLUE (Wang et al., 2019) tasks. Similar efforts have been made for other languages (Shavrina et al., 2020; Žagar and Robnik-Šikonja, 2022).

## E.3 Baseline Comparison
Table E.9 presents a comparison of the ablation models with other relevant Portuguese and multilingual baselines. Models are ranked by Normalized Performance Metric (NPM) (Pires_2023) (see Section 5), computed as the average of normalized scores across all five benchmarks.

## 3.1.4 Filtering: Neural Network-Based Selection
We tested the classifier developed by Penedo et al., 2024a in our test set of Portuguese documents, and observed a significantly inferior performance in Portuguese compared to its results in English. This discrepancy is expected, as the classifier is a small model trained exclusively on English data. Consequently, this motivated us to develop our version of the classifier tailored to Portuguese.

## **Acknowledgements**
We contribute an open benchmark suite to support the development of the neural processing of Portuguese. In this initial version, this suite comprises 14 datasets for downstream tasks of various types, including single sentence tasks, similarity tasks, inference tasks, and reasoning tasks. To kick-start benchmarking for this language, these datasets were machine-translated from mainstream benchmarks in the literature and designated as PORTULAN ExtraGLUE.

## 7.6 Toward Continual Pretraining
To bridge this capability gap, continual pretraining—adapting larger multilingual base models to Portuguese using our curated datasets—represents a promising direction for future work. This approach has been extensively explored in the Portuguese NLP literature (Pires_2023; almeida2024sabia2newgenerationportuguese; almeida2025buildinghighqualitydatasetsportuguese), though with varying degrees of success.

## Abstract
Experiments on a diverse set of models reveal performance variability across linguistic dimensions, highlighting the need for comprehensive, variety-sensitive benchmarks that support further development of tools in pt-PT111https://github.com/AMALIA-LLM/alba-benchmark.

ALBA: A European Portuguese Benchmark for 

Evaluating Language and Linguistic Dimensions in Generative LLMs

## G.1.1 Evaluation Configuration
Table G.13 summarizes the configuration of benchmarks in the Portuguese evaluation suite from open-pt-llm-leaderboard.

## **Abstract**
**Keywords:** Machine translation, Portuguese, Benchmark, LoRA

## References
- Almeida et al., [2025] Almeida, T. S., Bonás, G. K., Santos, J. G. A., Abonizio, H., and Nogueira, R. (2025). TiEBe: A Benchmark for Assessing the Current Knowledge of Large Language Models. arXiv preprint arXiv:2501.07482, pages 1–15.
- Almeida et al., [2023] Almeida, T. S., Laitz, T., Bonás, G. K., and Nogueira, R. (2023). BLUEX: A Benchmark Based on Brazilian Leading Universities Entrance Exams. In Brazilian Conference on Intelligent Systems, pages 337–347. Springer.

## **Bibliographical References**
- Alex Wang, Amanpreet Singh, Julian Michael, Felix Hill, Omer Levy, and Samuel Bowman. 2018. GLUE: A multi-task benchmark and analysis platform for natural language understanding. In _Proceedings of the 2018 EMNLP Workshop BlackboxNLP: Analyzing and Interpreting Neural Networks for NLP_ , pages 353–355, Brussels, Belgium. Association for Computational Linguistics.

## References
- PORTULAN ExtraGLUE datasets and models: kick-starting a benchmark for the neural processing of Portuguese. In Workshop on Building and Using Comparable Corpora (BUCC) @ LREC-COLING 2024, P. Zweigenbaum, R. Rapp, and S. Sharoff (Eds.), pp. 24–34. External Links: Link Cited by: §2.
- Broken words, broken performance: effect of tokenization on performance of llms. External Links: 2512.21933, Link Cited by: §3.2.4.

