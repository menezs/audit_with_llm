## **Abstract**
The resulting PORTULAN ExtraGLUE benchmark is a basis for research on Portuguese whose improvement can be pursued in future work. Similarly, the respective fine-tuned neural language models, developed with a low-rank adaptation approach, are made available as baselines that can stimulate future work on the neural processing of Portuguese. All datasets and models have been developed and are made available for two variants of Portuguese: European and Brazilian.

## European Portuguese Benchmarks.
Evaluation benchmarks for pt-PT have been developed using a variety of approaches. Some benchmarks are derived via MT from English resources; for example, PORTULAN ExtraGLUE Osório et al. (2024) builds on the GLUE Wang et al. (2019) and SuperGLUE Wang et al. (2020), enabling Portuguese models to be evaluated on tasks originally designed for English. Other benchmarks are manually translated to preserve subtle linguistic distinctions.

## **Acknowledgements**
We contribute an open benchmark suite to support the development of the neural processing of Portuguese. In this initial version, this suite comprises 14 datasets for downstream tasks of various types, including single sentence tasks, similarity tasks, inference tasks, and reasoning tasks. To kick-start benchmarking for this language, these datasets were machine-translated from mainstream benchmarks in the literature and designated as PORTULAN ExtraGLUE.

## **1. Introduction**
In this paper, we contribute to enriching the set of benchmarks publicly available for Portuguese by relying on MT applied to tasks from the well-known GLUE (Wang et al., 2018) and SuperGLUE (Wang et al., 2019) benchmarks, which were originally developed for English. We discuss the issues encountered with our approach and provide versions of several tasks for European (pt-PT) and Brazilian (pt-BR) Portuguese, which altogether we named PORTULAN ExtraGLUE.

## 1 Introduction
Though we focus on Portuguese, we believe our findings and pipeline can be replicated for other languages.

## Abstract
As Large Language Models (LLMs) expand across multilingual domains, evaluating their performance in under-represented languages becomes increasingly important. European Portuguese (pt-PT) is particularly affected, as existing training data and benchmarks are mainly in Brazilian Portuguese (pt-BR).

## **4. PORTULAN ExtraGLUE**
In fact, the inner workings of MT and the differences between languages (in our case, English and Portuguese) may impact the validity of the gold labels in supervised tasks. This is something we analyze in this section before providing details on the PORTULAN ExtraGLUE datasets we obtained. 

For MT, we use DeepL[4] , a commercial MT tool that tailors translation to two Portuguese variants, European (pt-PT) and Brazilian (pt-BR).

## 5.1 Motivation
Evaluations guide LLM development by revealing model capabilities and learning progress (fourrier2025_the_llm_evaluation_guidebook). However, not all benchmarks provide equally reliable signals, particularly during pretraining. In our previous work with Tucano (correa2025tucanoadvancingneuraltext), we observed that certain Portuguese benchmarks exhibited minimal improvement as models were trained on more data, raising questions about their effectiveness for tracking pretraining progress.

## References
- PORTULAN ExtraGLUE datasets and models: kick-starting a benchmark for the neural processing of Portuguese. In Workshop on Building and Using Comparable Corpora (BUCC) @ LREC-COLING 2024, P. Zweigenbaum, R. Rapp, and S. Sharoff (Eds.), pp. 24–34. External Links: Link Cited by: §2.
- Broken words, broken performance: effect of tokenization on performance of llms. External Links: 2512.21933, Link Cited by: §3.2.4.

## Linguistics Benchmarks.
In addition, other Portuguese linguistics benchmarks are unavailable in pt-PT, such as BRoverbs Almeida et al. (2025), which evaluates the comprehension of pt-BR proverbs.

## **5. Albertina LoRA Models**
We train and make available a set of fine-tuned lowrank adaptations of Albertina-based language models. For several PORTULAN ExtraGLUE datasets, we fine-tune a 1.5B Albertina language model for two Portuguese variants, European (pt-PT) and Brazilian (pt-BR). The resulting models are a practical validation for the created datasets.

## 5.1 Motivation
To investigate this systematically, we analyze the widely used Portuguese evaluation suite developed by open-pt-llm-leaderboard, which includes nine benchmarks spanning exam-based question answering (ENEM, BLUEX, OAB), natural language inference (ASSIN2 RTE, FAQUAD NLI), semantic similarity (ASSIN2 STS), and classification (HateBR, PT Hate Speech, TweetSentBR). All benchmarks are implemented as generative tasks that require the model to produce free-form text responses.

## 2 Taxonomy and Roadmap
The crucial aspect of evaluating MLLMs performance is addressed through a comprehensive review of benchmarks and datasets, emphasizing the importance of balanced evaluation across diverse languages, including low-resource languages.

## **2 Related Work**
There have been exceptions, such as SQuAD (Rajpurkar et al., 2016) and XQuAd (Artetxe et al., 2019), ATIS (Price, 1990), its Hindi and Turkish extension (Upadhyay et al., 2018), and MultiATIS++ (Xu et al., 2020), and Snips (Coucke et al., 2018) with its addition of French (Saade et al., 2019), where researchers have extended popular English benchmark datasets to new languages.

## European Portuguese Benchmarks.
While translation enables rapid expansion of benchmarks across languages, many linguistic phenomena do not transfer cleanly, potentially compromising evaluation validity. This limitation has motivated the creation of resources designed natively in Portuguese. ALBA addresses this challenge by covering multiple linguistic dimensions and being developed entirely in pt-PT from the outset.

## 1 Introduction
Multilingual initiatives such as mC4 [Xue,, 2020], BLOOM [Le Scao et al.,, 2023], MADLAD [Kudugunta et al.,, 2024], and CulturaX [Nguyen et al.,, 2024] have attempted to bridge this gap. However, their aim to support over a hundred languages simultaneously often results in limited per-language representation [Le Scao et al.,, 2023] and inconsistent data quality across languages [Kreutzer et al.,, 2022].

## **2. Related Work**
> 1For instance, treebank annotations (Nivre et al., 2020) are available, but do not comprise benchmarks _per se_ . 

several GLUE (Wang et al., 2018) and SuperGLUE (Wang et al., 2019) tasks. Similar efforts have been made for other languages (Shavrina et al., 2020; Žagar and Robnik-Šikonja, 2022).

## 1 Overview
Our models achieve strong gains over prior open Portuguese baselines and outperform similarly sized multilingual models across multiple Portuguese benchmarks. Finally, we release a comprehensive evaluation harness for Portuguese that supports assessment at both early and late training stages, including long-context settings.

In summary, our main contributions are:

## 2.1 Language Specialization
While most LLM development has focused on English, due to its abundant resources and research attention, several studies have shown that specializing models in a target language can yield substantial performance gains, particularly on benchmarks in that language [Gogoulou et al.,, 2024; Almeida et al.,, 2024; Abonizio et al.,, 2024; Pipatanakul et al.,, 2023; Bai et al.,, 2023; Martins et al.,, 2024; Nguyen et al.,, 2023].

## **4.4. Machine-translated tasks**
Table 1: PORTULAN ExtraGLUE datasets. For each task, we include the size of each partition, the number of tokens in each Portuguese variant, and results from the sample analysis in percentages (mt _e_ = machine translation errors, lab _e_ = corrupted labels, and low _q_ = low-quality translated samples). 

of the ReCoRD task on named entities and the issues encountered and described in Section 4.3, we abstain from translating this dataset as well.

