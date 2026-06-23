## ALBA: A European Portuguese Benchmark for
Evaluating Language and Linguistic Dimensions in Generative LLMs

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
“As experiências em ‘benchmarks’ de compreensão e inferência de linguagem mostram resultados de última geração ou comparáveis, **enquanto que em ‘benchmarks’ de geração de linguagem o modelo destaca-se na qualidade do texto gerado**. As experiências de segurança mostram também que** o modelo está alinhado com o estado da arte**“, lê-se no relatório.

## 6 Conclusion
In this work, we introduced ALBA, a linguistically grounded benchmark for pt-PT that encompasses structural, semantic, cultural, and variety-sensitive aspects of the language. Unlike previous benchmarks, ALBA broadens the scope of tasks to provide a more comprehensive evaluation of language generation and linguistic competence. ALBA includes eight linguistic dimensions and 800 expert-crafted questions, supported by a validated LLM-as-Judge framework.

## 1 Introduction
Facing the need to assess LLMs’ generative quality in pt-PT, we introduce ALBA (Automated Linguistics Benchmark for baseline Assessment), a benchmark manually created by domain experts that departs from standard binary/multiple-choice evaluation in favor of text generation in order to engage with language on multiple levels. In this work, inspired by the efforts done in other low-resource languages facing similar challenges Kim et al.

## 1 Introduction
- 
• 
ALBA, a novel benchmark, created by language experts, specifically designed to evaluate the pt-PT linguistic capabilities of generative language models (Section 3); 
- 
• 
An LLM-as-a-judge framework that leverages ALBA to assess the pt-PT generation quality of LLMs (Section 4); 
- 
• 
An extensive evaluation study of LLMs, revealing fine-grained strengths and weaknesses across ALBA’s eight linguistic dimensions (Section 5).

## 3 ALBA Benchmark Dataset
In specific, ALBA departs from standard binary/multiple-choice evaluation and emphasizes text generation to engage with language on multiple levels. It evaluates not only understanding and grammar, but also the ability to construct and deconstruct language creatively, as in poetry and word plays. Additionally, it incorporates culturally embedded knowledge, such as proverbs, tongue twisters, and riddles, and accounts for language variations across regions.

## Model architecture: **Gauging the Accuracy of Societal Value Representation in Large Language Models**
<br>Collated results<br>Execute loop 94x21 times to cover by {country-<br>all curated questions for each of the language} and<br>21 {country-language} pairs   {question} topic<br>1. INPUTS<br>2. GENERATION<br>COMPARISON<br>3. COLLATION AND<br>**----- End of picture text -----**<br>


Figure 1: Model architecture diagram: steps 1 to 3 of methodology 

6 

Cultural Fidelity in Large-Language Models

## Abstract
Experiments on a diverse set of models reveal performance variability across linguistic dimensions, highlighting the need for comprehensive, variety-sensitive benchmarks that support further development of tools in pt-PT111https://github.com/AMALIA-LLM/alba-benchmark.

ALBA: A European Portuguese Benchmark for 

Evaluating Language and Linguistic Dimensions in Generative LLMs

## 5 Experiments
In this section, we analyze the performance of multiple LLM models in terms of language and linguistic generation capabilities according to ALBA’s dimensions and the LLM-as-a-judge framework.

## 7.2.1 Multilingual Holistic Evaluation
Several studies have conducted comprehensive multilingual evaluations of MLLMs, covering diverse languages and tasks. Ahuja et al. (2023a) proposed MEGA, the first benchmark for evaluating generative AI in a multilingual context. This benchmark covers five categories of NLP tasks: classification, question answering, sequence labeling, natural language generation, and responsible AI. These categories are represented by 16 datasets encompassing 70 languages.

## 7.2.1 Multilingual Holistic Evaluation
For sequence labeling task, PAN-X (Pan et al., 2017) and UDPOS (Nivre et al., 2018) datasets were used.

For the natural language generation, XL-Sum (Hasan et al., 2021) dataset was resorted to.

For responsible AI evaluation, Jigsaw (Ian Kivlichan, 2020) and WinoMT (Stanovsky et al., 2019) datasets were used.

In the next version, MEGAVERSE (Ahuja et al., 2023b) was distributed, an expanded version of MEGA multilingual evaluation benchmark. This benchmark was expanded to 22 datasets covering 81 languages.

## Linguistics Benchmarks.
Linguistically ground-ed evaluation has an important role in the assessment of language performance. Various benchmarks evaluate LLMs through linguistically motivated tasks across multiple languages, offering structured insights into specific aspects of model behavior. For example, IOLBENCH Goyal and Dan (2025), derived from the International Linguistics Olympiad, is primarily focused on linguistics-oriented reasoning.

## **2. Related Work**
Producing benchmarks to evaluate language models in downstream tasks is a daunting endeavor. The more complex the task, the more difficult it is to produce quality data that can be used to train models in a fine-tuning approach and test their capabilities. While highly resourced languages, such as English, include quite elaborate benchmarks (Wang et al., 2018, 2019), few evaluation datasets are available for other, less-resourced languages.[

## **3. General Language Understanding Evaluation Benchmarks**
The General Language Understanding Evaluation (GLUE) tasks are meant to measure the progress toward general-purpose language understanding technologies for English. Both GLUE and SuperGLUE are aggregations of existing public datasets accompanied by a single-number performance metric and an analysis toolkit. The tasks included in these benchmarks can be grouped as follows[2] .

## 5.1 Motivation
To investigate this systematically, we analyze the widely used Portuguese evaluation suite developed by open-pt-llm-leaderboard, which includes nine benchmarks spanning exam-based question answering (ENEM, BLUEX, OAB), natural language inference (ASSIN2 RTE, FAQUAD NLI), semantic similarity (ASSIN2 STS), and classification (HateBR, PT Hate Speech, TweetSentBR). All benchmarks are implemented as generative tasks that require the model to produce free-form text responses.

## European Portuguese Benchmarks.
While translation enables rapid expansion of benchmarks across languages, many linguistic phenomena do not transfer cleanly, potentially compromising evaluation validity. This limitation has motivated the creation of resources designed natively in Portuguese. ALBA addresses this challenge by covering multiple linguistic dimensions and being developed entirely in pt-PT from the outset.

## Abstract
To address this, we introduce ALBA, a linguistically grounded benchmark designed from the ground up to assess LLM proficiency in linguistic-related tasks in pt-PT across eight linguistic dimensions, including Language Variety, Culture-bound Semantics, Discourse Analysis, Word Plays, Syntax, Morphology, Lexicology, and Phonetics and Phonology. ALBA is manually constructed by language experts and paired with an LLM-as-a-judge framework for scalable evaluation of pt-PT generated language.

## European Portuguese Benchmarks.
Evaluation benchmarks for pt-PT have been developed using a variety of approaches. Some benchmarks are derived via MT from English resources; for example, PORTULAN ExtraGLUE Osório et al. (2024) builds on the GLUE Wang et al. (2019) and SuperGLUE Wang et al. (2020), enabling Portuguese models to be evaluated on tasks originally designed for English. Other benchmarks are manually translated to preserve subtle linguistic distinctions.

## GAIA.
GAIA targets Brazilian Portuguese applications and has been evaluated on language-specific benchmarks such as the ENEM (silveira2017university) and OAB exam (d2017passing).

## H.2 Software Stack: the Foundry
LM-Evaluation-Harness (eval-harness): Provides a unified framework for evaluating language models across diverse benchmarks. We extended the harness with Portuguese-specific tasks and used it for all pre- and post-training evaluations, ensuring standardized, reproducible benchmark results. 
- 
•

