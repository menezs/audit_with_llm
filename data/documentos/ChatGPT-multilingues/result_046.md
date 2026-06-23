## Abstract
As Large Language Models (LLMs) expand across multilingual domains, evaluating their performance in under-represented languages becomes increasingly important. European Portuguese (pt-PT) is particularly affected, as existing training data and benchmarks are mainly in Brazilian Portuguese (pt-BR).

## Language Evaluation Benchmarks.
Although benchmarks for evaluating the quality of LLM language output have been previously developed, research efforts predominantly focus on high-resource languages, while low-resource languages are often confined to machine translation benchmarks. This limitation is not unique to pt-PT, as many languages similarly lack evaluation benchmarks developed for native-language assessment.

## European Portuguese Benchmarks.
While translation enables rapid expansion of benchmarks across languages, many linguistic phenomena do not transfer cleanly, potentially compromising evaluation validity. This limitation has motivated the creation of resources designed natively in Portuguese. ALBA addresses this challenge by covering multiple linguistic dimensions and being developed entirely in pt-PT from the outset.

## 1 Introduction
Existing evaluation frameworks for pt-PT suffer from two major limitations. First, most benchmarks are English-centric or rely on machine translation from English Lai et al. (2023); Thellmann et al. (2024). While MT offers a scalable and convenient solution, it introduces a systemic bias that obscures language-specific phenomena such as wordplay, rhyme, or idiomatic expressions, making it unsuitable for fine-grained linguistic evaluation.

## 1 Introduction
European Portuguese (pt-PT) exemplifies this issue, as data is overwhelmingly dominated by Brazilian Portuguese (pt-BR), leading to systematic biases in which pt-PT is frequently conflated with pt-BR during both training and evaluation. As a result, various assessments provide only a partial, and often misleading, picture of LLM capabilities for the pt-PT variety.

## 1 Introduction
(2024); Norman et al. (2025), we propose a selection of eight linguistic dimensions to evaluate the linguistic quality of LLMs for European Portuguese (pt-PT): Language Variety, Culture-bound Semantics, Discourse Analysis, Word Plays, Syntax, Morphology, Lexicology, and Phonetics and Phonology (Figure 1).

## Abstract
Experiments on a diverse set of models reveal performance variability across linguistic dimensions, highlighting the need for comprehensive, variety-sensitive benchmarks that support further development of tools in pt-PT111https://github.com/AMALIA-LLM/alba-benchmark.

ALBA: A European Portuguese Benchmark for 

Evaluating Language and Linguistic Dimensions in Generative LLMs

## 3.2.1 Language Variety
Moreover, we intend to evaluate LLMs’ ability to discern the richness of pt-PT through regional variations, i.e., local words and phrases, that are specific to various parts of a country (Crystal, 2010, p. 72). In our case, the focus are terms and expressions used in different parts of mainland Portugal (Center, North, Trás-os-Montes, Alentejo, Algarve) and in the islands (archipelagos of Madeira and Azores).

## 5.1 Motivation
To investigate this systematically, we analyze the widely used Portuguese evaluation suite developed by open-pt-llm-leaderboard, which includes nine benchmarks spanning exam-based question answering (ENEM, BLUEX, OAB), natural language inference (ASSIN2 RTE, FAQUAD NLI), semantic similarity (ASSIN2 STS), and classification (HateBR, PT Hate Speech, TweetSentBR). All benchmarks are implemented as generative tasks that require the model to produce free-form text responses.

## **B.3 The "Spillover" Effect and Its Implications**
The observed "spillover" effect in high-resource languages spoken across multiple countries contributing adds another layer of complexity to the issue of language representation in LLMs. While these languages benefit from a larger pool of online resources, the models may struggle to distinguish between regional variations in societal values. This phenomenon underscores the need for more nuanced, region-specific training data even for widely spoken languages.

## **ABSTRACT**
Weaker performance in low-resource languages, especially prominent in the Global South, may worsen digital divides. We discuss strategies proposed to address this, including developing multilingual LLMs from the ground up and enhancing fine-tuning on diverse linguistic datasets, as seen in African language initiatives. 

_**K**_ **eywords** Low-resource languages _·_ Large-language models _·_ Value representation

## H.2 Software Stack: the Foundry
LM-Evaluation-Harness (eval-harness): Provides a unified framework for evaluating language models across diverse benchmarks. We extended the harness with Portuguese-specific tasks and used it for all pre- and post-training evaluations, ensuring standardized, reproducible benchmark results. 
- 
•

## 3.2.1 Language Variety
This dimension evaluates LLMs’ ability to distinguish between pt-PT and pt-BR. It further extends this distinction to dialectal variation, defined as “a way of talking that belongs to a particular part of a country” (Crystal, 2010, p. 72), by targeting regionalisms. The existence of multiple varieties of Portuguese, coupled with the resource disparity between pt-BR and pt-PT, makes it challenging to obtain an output from an LLM without the influence of pt-BR, even when using a pt-PT input.

## 2.1 Language Specialization
While most LLM development has focused on English, due to its abundant resources and research attention, several studies have shown that specializing models in a target language can yield substantial performance gains, particularly on benchmarks in that language [Gogoulou et al.,, 2024; Almeida et al.,, 2024; Abonizio et al.,, 2024; Pipatanakul et al.,, 2023; Bai et al.,, 2023; Martins et al.,, 2024; Nguyen et al.,, 2023].

## 1 Introduction
In this work, we focus on Portuguese, a language that remains underexplored in LLM research. Despite being the fifth most spoken language worldwide, Portuguese still has a limited amount of large-scale pretraining corpus. To address this, we investigate methods for constructing high-quality Portuguese corpora through large-scale web crawls from Common Crawl, applying various preprocessing and filtering techniques.

## References
- BRoverbs – measuring how much llms understand portuguese proverbs. External Links: 2509.08960, Link Cited by: §2.
- Apertus: democratizing open and compliant llms for global language environments. CoRR abs/2509.14233. External Links: Link, Document, 2509.14233 Cited by: Table 3.
- Language models are few-shot learners. In NeurIPS 2020, December 6-12, 2020, virtual, External Links: Link Cited by: §4.1.

## 1 Introduction
The present survey aims to fill this gap by providing a comprehensive survey of the research on MLLMs. We will analyze the specific challenges MLLMs face in handling linguistic diversity, thus including non-English and low-resource languages, and explore data construction strategies, model training and fine-tuning approaches, as well as core responsible AI issues. Furthermore, we will delve into the practical challenges of deploying MLLMs in real-world language communities and application domains.

## **6 Discussion**
Our research findings on language representation in large language models (LLMs) provide insightful perspectives on the current state of AI development and its implications for global linguistic diversity. As the above analysis reveals, the number of online websites in a particular language underscores the significant influence of digital presence on AI performance based on around 40% of the variance in GPT-4’s ability to represent a country’s societal values.

## Abstract
We show that adapting a model to the target language leads to performance improvements, reinforcing the importance of high-quality, language-specific data. While our case study focuses on Portuguese, our methods are applicable to other languages, offering insights for multilingual LLM development.

## 10.1 Democratizing Language Technology
Beyond supporting a multitude of languages, a crucial aspect of linguistic diversity lies in the rich tapestry of language variations and dialects. MLLMs frequently struggle with these nuances, as they deviate significantly from standardized language forms commonly used in training data. Therefore, future research must focus on incorporating dialectal information during both training and evaluation.

