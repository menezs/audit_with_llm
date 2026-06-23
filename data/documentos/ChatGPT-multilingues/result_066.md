## 4 ALBA’s LLM-as-a-Judge Framework
Given the complexity of evaluating linguistic competence across multiple dimensions and the subjective nature of assessing open-ended responses, we adopted an LLM-as-a-judge approach for evaluating model outputs Gu et al. (2024). This methodology allows for scalable evaluation while maintaining the nuanced understanding required for linguistic assessment.

Our judge selection methodology consists of three stages:

## Abstract
To address this, we introduce ALBA, a linguistically grounded benchmark designed from the ground up to assess LLM proficiency in linguistic-related tasks in pt-PT across eight linguistic dimensions, including Language Variety, Culture-bound Semantics, Discourse Analysis, Word Plays, Syntax, Morphology, Lexicology, and Phonetics and Phonology. ALBA is manually constructed by language experts and paired with an LLM-as-a-judge framework for scalable evaluation of pt-PT generated language.

## European Portuguese Benchmarks.
While translation enables rapid expansion of benchmarks across languages, many linguistic phenomena do not transfer cleanly, potentially compromising evaluation validity. This limitation has motivated the creation of resources designed natively in Portuguese. ALBA addresses this challenge by covering multiple linguistic dimensions and being developed entirely in pt-PT from the outset.

## 5.3 Results Analysis
The results obtained on ALBA are consistent with previously established trends in the evaluation of LLMs on linguistic tasks. As observed in other benchmarks Li and Wang (2024); Norman et al. (2025); Waldis et al. (2024), LLMs tend to perform well on syntactic, lexical, and discourse-level tasks, while exhibiting substantially lower performance in other linguistic dimensions.

## 3.3 Evaluation
A fundamental aspect of our study is to evaluate how well the trained LLMs perform on Portuguese tasks. We chose to use the Poeta benchmark [Pires et al.,, 2023].

The Poeta benchmark consists of 14 diverse Portuguese tasks that cover a range of challenges and was first introduced alongside the Sabiá models [Pires et al.,, 2023]. A detailed list of these tasks and their respective types is provided in Table 2.

## 6 Conclusion
In this work, we introduced ALBA, a linguistically grounded benchmark for pt-PT that encompasses structural, semantic, cultural, and variety-sensitive aspects of the language. Unlike previous benchmarks, ALBA broadens the scope of tasks to provide a more comprehensive evaluation of language generation and linguistic competence. ALBA includes eight linguistic dimensions and 800 expert-crafted questions, supported by a validated LLM-as-Judge framework.

## 5.1 Motivation
To investigate this systematically, we analyze the widely used Portuguese evaluation suite developed by open-pt-llm-leaderboard, which includes nine benchmarks spanning exam-based question answering (ENEM, BLUEX, OAB), natural language inference (ASSIN2 RTE, FAQUAD NLI), semantic similarity (ASSIN2 STS), and classification (HateBR, PT Hate Speech, TweetSentBR). All benchmarks are implemented as generative tasks that require the model to produce free-form text responses.

## 1 Introduction
By moving beyond machine translation-based datasets, ALBA offers a linguistically faithful and variety-aware framework that advances the assessment of LLM proficiency in linguistic-related tasks in pt-PT.

## 5 Experiments
In this section, we analyze the performance of multiple LLM models in terms of language and linguistic generation capabilities according to ALBA’s dimensions and the LLM-as-a-judge framework.

## 1 Introduction
To support scalable and reliable evaluation, we further propose a rigorously validated LLM-as-a-judge framework Gu et al. (2024) for scoring open-ended responses. This judge was calibrated against expert annotations, ensuring alignment with native-speaker intuition while enabling systematic comparison across models. Our contributions are threefold:

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
No futuro, “iremos explorar outros métodos de aprendizagem por reforço e desenvolveremos novas combinações de dados de treino para melhorar as capacidades de raciocínio no PT-PT”. Ou seja, na prática estes resultados** indicam que o Amália está a tornar-se fiável como assistente em português europeu.**

## 6 Conclusion
In summary, ALBA provides a language attuned framework to measure proficiency in linguistic-related tasks in pt-PT. Future work should expand these capabilities to additional under-represented languages and linguistic phenomena, enhancing its coverage, relevance, and utility.

## 5.3 Portuguese Suite Construction
Motivated by these findings, we construct an improved Portuguese evaluation suite by integrating tasks from the LM-Evaluation-Harness (eval-harness) that have demonstrated reliable pretraining signals in prior work (Corr_a_2025). Unlike the generative-task-only design of open-pt-llm-leaderboard suite, we employ log-likelihood evaluations in two formats:

## H.2 Software Stack: the Foundry
LM-Evaluation-Harness (eval-harness): Provides a unified framework for evaluating language models across diverse benchmarks. We extended the harness with Portuguese-specific tasks and used it for all pre- and post-training evaluations, ensuring standardized, reproducible benchmark results. 
- 
•

## 1 Introduction
Facing the need to assess LLMs’ generative quality in pt-PT, we introduce ALBA (Automated Linguistics Benchmark for baseline Assessment), a benchmark manually created by domain experts that departs from standard binary/multiple-choice evaluation in favor of text generation in order to engage with language on multiple levels. In this work, inspired by the efforts done in other low-resource languages facing similar challenges Kim et al.

## **1. Introduction**
As a way of their practical validation, for most tasks, we include experimental evaluation of different Portuguese language models fine-tuned with the respective datasets. Hence, for many of them, these will be the first models to address that task in Portuguese, and we thus contribute the first baselines for them. To that end, we resort to the encoder Albertina language model (Rodrigues et al., 2023) and the low-rank adaptation approach (Hu et al., 2022).

## 7.2.2 Multilingual Task-Specific Evaluation
LLMs are able to solve diverse kind of tasks, from question answering to dialogue generation and including translation, among many others. The trained MLLMs have strengths in supporting tasks in diverse kind of languages as they are trained in multilingual datasets. Recent studies have explored the multilingual evaluation of LLMs in specific tasks.

## 4.1 LLM Judge Configuration
We systematically explored the LLM-as-a-judge configuration space to identify the setup that best aligns automated evaluations with human judgments. In particular, we examined the effects of prompt language, few-shot example selection, and the choice of judge model.

## Expert-based Reference Questions.
For each dimension, diverse and curated questions were created, resulting in a total of 800 questions, with 100 per dimension, created in two rounds. In the initial round, 30 questions per dimension were created along with corresponding answers for LLM-as-a-Judge validation. In the second round, 70 further questions were created. All questions were created by two language experts (co-authors) holding Master’s degrees in linguistics-related fields and with expertise in European Portuguese.

## Abstract
Abstract. The performance of large language models (LLMs) is deeply influenced by the quality and composition of their training data. While much of the existing work has centered on English, there remains a gap in understanding how to construct effective training corpora for other languages. We explore scalable methods for building web-based corpora for LLMs. We apply them to build a new 120B token corpus in Portuguese that achieves competitive results to an industrial-grade corpus.

