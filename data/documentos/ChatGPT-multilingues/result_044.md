## 10.2 Towards Culturally-Aware and Adaptive MLLMs
Moreover, developing evaluation metrics that capture cultural nuances is crucial. These metrics should move beyond simple accuracy and fluency, assessing aspects such as cultural sensitivity, appropriateness, and the ability to adapt communication styles based on cultural context. This shift towards culturally-aware evaluation will encourage the development of MLLMs that are not only proficient in multiple languages but also respectful and understanding of the diverse cultures they represent.

## European Portuguese Benchmarks.
Evaluation benchmarks for pt-PT have been developed using a variety of approaches. Some benchmarks are derived via MT from English resources; for example, PORTULAN ExtraGLUE Osório et al. (2024) builds on the GLUE Wang et al. (2019) and SuperGLUE Wang et al. (2020), enabling Portuguese models to be evaluated on tasks originally designed for English. Other benchmarks are manually translated to preserve subtle linguistic distinctions.

## 10.2 Towards Culturally-Aware and Adaptive MLLMs
Developing truly multilingual AI necessitates moving beyond purely linguistic considerations and embracing the rich tapestry of cultural nuances embedded within language. Towards this goal, building culturally-aware and adaptive MLLMs is a critical research frontier. Current MLLMs, often trained predominantly on English data, risk perpetuating cultural biases and failing to capture the diverse perspectives and values reflected in different languages and cultures.

## Abstract
As Large Language Models (LLMs) expand across multilingual domains, evaluating their performance in under-represented languages becomes increasingly important. European Portuguese (pt-PT) is particularly affected, as existing training data and benchmarks are mainly in Brazilian Portuguese (pt-BR).

## Language Evaluation Benchmarks.
Although benchmarks for evaluating the quality of LLM language output have been previously developed, research efforts predominantly focus on high-resource languages, while low-resource languages are often confined to machine translation benchmarks. This limitation is not unique to pt-PT, as many languages similarly lack evaluation benchmarks developed for native-language assessment.

## **5.1. Set up**
prove this benchmark with manual curation of the datasets (in particular, the test sets) and expand it with new ones. Additionally, developing new datasets from scratch may better reflect the language and the cultures latent within language variants (which go well beyond European and Brazilian ones). Evolving these in a leaderboard would help foster research in the Portuguese language.

## **1. Introduction**
In this paper, we contribute to enriching the set of benchmarks publicly available for Portuguese by relying on MT applied to tasks from the well-known GLUE (Wang et al., 2018) and SuperGLUE (Wang et al., 2019) benchmarks, which were originally developed for English. We discuss the issues encountered with our approach and provide versions of several tasks for European (pt-PT) and Brazilian (pt-BR) Portuguese, which altogether we named PORTULAN ExtraGLUE.

## Linguistics Benchmarks.
In addition, other Portuguese linguistics benchmarks are unavailable in pt-PT, such as BRoverbs Almeida et al. (2025), which evaluates the comprehension of pt-BR proverbs.

## **3. General Language Understanding Evaluation Benchmarks**
The General Language Understanding Evaluation (GLUE) tasks are meant to measure the progress toward general-purpose language understanding technologies for English. Both GLUE and SuperGLUE are aggregations of existing public datasets accompanied by a single-number performance metric and an analysis toolkit. The tasks included in these benchmarks can be grouped as follows[2] .

## European Portuguese Benchmarks.
While translation enables rapid expansion of benchmarks across languages, many linguistic phenomena do not transfer cleanly, potentially compromising evaluation validity. This limitation has motivated the creation of resources designed natively in Portuguese. ALBA addresses this challenge by covering multiple linguistic dimensions and being developed entirely in pt-PT from the outset.

## References
- Towards multilingual LLM evaluation for european languages. CoRR abs/2410.08928. External Links: Link, Document, 2410.08928 Cited by: §1.
- Holmes: a benchmark to assess the linguistic competence of language models. External Links: 2404.18923, Link Cited by: §5.3, §5.3.
- SuperGLUE: a stickier benchmark for general-purpose language understanding systems. External Links: 1905.00537, Link Cited by: §2.

## 1 Introduction
Existing evaluation frameworks for pt-PT suffer from two major limitations. First, most benchmarks are English-centric or rely on machine translation from English Lai et al. (2023); Thellmann et al. (2024). While MT offers a scalable and convenient solution, it introduces a systemic bias that obscures language-specific phenomena such as wordplay, rhyme, or idiomatic expressions, making it unsuitable for fine-grained linguistic evaluation.

## 7.2.1 Multilingual Holistic Evaluation
Several studies have conducted comprehensive multilingual evaluations of MLLMs, covering diverse languages and tasks. Ahuja et al. (2023a) proposed MEGA, the first benchmark for evaluating generative AI in a multilingual context. This benchmark covers five categories of NLP tasks: classification, question answering, sequence labeling, natural language generation, and responsible AI. These categories are represented by 16 datasets encompassing 70 languages.

## 5.1 Motivation
To investigate this systematically, we analyze the widely used Portuguese evaluation suite developed by open-pt-llm-leaderboard, which includes nine benchmarks spanning exam-based question answering (ENEM, BLUEX, OAB), natural language inference (ASSIN2 RTE, FAQUAD NLI), semantic similarity (ASSIN2 STS), and classification (HateBR, PT Hate Speech, TweetSentBR). All benchmarks are implemented as generative tasks that require the model to produce free-form text responses.

## 1 Introduction
(2024); Norman et al. (2025), we propose a selection of eight linguistic dimensions to evaluate the linguistic quality of LLMs for European Portuguese (pt-PT): Language Variety, Culture-bound Semantics, Discourse Analysis, Word Plays, Syntax, Morphology, Lexicology, and Phonetics and Phonology (Figure 1).

## **1. Introduction**
However, most research in NLP has focused on the English language (Bender, 2011), and as a consequence, many other languages lack sufficient resources – in particular, benchmarks for neural language models.

## **2. Related Work**
Producing benchmarks to evaluate language models in downstream tasks is a daunting endeavor. The more complex the task, the more difficult it is to produce quality data that can be used to train models in a fine-tuning approach and test their capabilities. While highly resourced languages, such as English, include quite elaborate benchmarks (Wang et al., 2018, 2019), few evaluation datasets are available for other, less-resourced languages.[

## Abstract
Experiments on a diverse set of models reveal performance variability across linguistic dimensions, highlighting the need for comprehensive, variety-sensitive benchmarks that support further development of tools in pt-PT111https://github.com/AMALIA-LLM/alba-benchmark.

ALBA: A European Portuguese Benchmark for 

Evaluating Language and Linguistic Dimensions in Generative LLMs

## Abstract
We show that adapting a model to the target language leads to performance improvements, reinforcing the importance of high-quality, language-specific data. While our case study focuses on Portuguese, our methods are applicable to other languages, offering insights for multilingual LLM development.

## 7.2 Multilingual Evaluation Benchmarks and Datasets
The evaluation of MLLMs should cover various dimensions, including accuracy, alignment with human values and safety. In the context of multilingual evaluation, these dimensions should be evaluated for each language, from high-resource to low-resource languages. In this section, we divide the evaluation benchmarks of MLLMs into a holistic evaluation and a task-specific, alignment and safety evaluation. We summarize the available datasets in Table 3.

