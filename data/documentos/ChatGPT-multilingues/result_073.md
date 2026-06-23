## 6 Conclusion
In summary, ALBA provides a language attuned framework to measure proficiency in linguistic-related tasks in pt-PT. Future work should expand these capabilities to additional under-represented languages and linguistic phenomena, enhancing its coverage, relevance, and utility.

## European Portuguese Benchmarks.
While translation enables rapid expansion of benchmarks across languages, many linguistic phenomena do not transfer cleanly, potentially compromising evaluation validity. This limitation has motivated the creation of resources designed natively in Portuguese. ALBA addresses this challenge by covering multiple linguistic dimensions and being developed entirely in pt-PT from the outset.

## 1 Introduction
Facing the need to assess LLMs’ generative quality in pt-PT, we introduce ALBA (Automated Linguistics Benchmark for baseline Assessment), a benchmark manually created by domain experts that departs from standard binary/multiple-choice evaluation in favor of text generation in order to engage with language on multiple levels. In this work, inspired by the efforts done in other low-resource languages facing similar challenges Kim et al.

## 3 ALBA Benchmark Dataset
In specific, ALBA departs from standard binary/multiple-choice evaluation and emphasizes text generation to engage with language on multiple levels. It evaluates not only understanding and grammar, but also the ability to construct and deconstruct language creatively, as in poetry and word plays. Additionally, it incorporates culturally embedded knowledge, such as proverbs, tongue twisters, and riddles, and accounts for language variations across regions.

## Abstract
Experiments on a diverse set of models reveal performance variability across linguistic dimensions, highlighting the need for comprehensive, variety-sensitive benchmarks that support further development of tools in pt-PT111https://github.com/AMALIA-LLM/alba-benchmark.

ALBA: A European Portuguese Benchmark for 

Evaluating Language and Linguistic Dimensions in Generative LLMs

## Abstract
To address this, we introduce ALBA, a linguistically grounded benchmark designed from the ground up to assess LLM proficiency in linguistic-related tasks in pt-PT across eight linguistic dimensions, including Language Variety, Culture-bound Semantics, Discourse Analysis, Word Plays, Syntax, Morphology, Lexicology, and Phonetics and Phonology. ALBA is manually constructed by language experts and paired with an LLM-as-a-judge framework for scalable evaluation of pt-PT generated language.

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

## 6 Conclusion
In this work, we introduced ALBA, a linguistically grounded benchmark for pt-PT that encompasses structural, semantic, cultural, and variety-sensitive aspects of the language. Unlike previous benchmarks, ALBA broadens the scope of tasks to provide a more comprehensive evaluation of language generation and linguistic competence. ALBA includes eight linguistic dimensions and 800 expert-crafted questions, supported by a validated LLM-as-Judge framework.

## 3 ALBA Benchmark Dataset
ALBA was developed with the goal of covering a wide range of linguistic aspects, organizing questions into different branches of linguistics to grasp the finer points of language from a macroscopic perspective, so as to obtain a baseline assessment of language and linguistic performance in generative LLMs.

## 1 Introduction
By moving beyond machine translation-based datasets, ALBA offers a linguistically faithful and variety-aware framework that advances the assessment of LLM proficiency in linguistic-related tasks in pt-PT.

## 10.3 Ensuring Safety, Fairness, and Interpretability
This requires moving beyond simply generating text to providing insights into how the model arrived at a particular conclusion or prediction. For example, methods like probing tasks and attention visualization can help reveal the underlying linguistic knowledge and reasoning processes employed by MLLMs.

## **2 Related Work**
size of language models (mBERT (Devlin, 2018), RoBERTa (Liu et al., 2019b), XLM (Lample and Conneau, 2019), XLM-R (Conneau et al., 2020), mBART (Liu et al., 2020), MARGE (Lewis et al., 2020), and mT5 (Xue et al., 2021) pre-trained on massively multilingual corpora have allowed for significant improvements in supporting them. However, the creation of evaluation datasets for specific tasks has not kept pace.

## 7.3 Multilingualism Evaluation
Recent approaches to evaluating the multilingual capabilities of MLLMs involve testing them with evaluation datasets and assessing the generated text (Zhao et al., 2024d; Aggarwal et al., 2024). However, a deep understanding of MLLMs’ multilingualism remains underexplored.

## 3.1 Methodology
Given the breadth of linguistics, priority was given to domains most relevant to LLM evaluation in pt-PT. In particular, ALBA is structured around eight core linguistic dimensions, carefully selected by language experts to capture essential aspects of the language. These dimensions encompass a broad range of linguistic capabilities: Language Variety, Culture-bound Semantics, Discourse Analysis, Word Plays, Syntax, Morphology, Lexicology, and Phonetics and Phonology.

## 7.2.1 Multilingual Holistic Evaluation
For sequence labeling task, PAN-X (Pan et al., 2017) and UDPOS (Nivre et al., 2018) datasets were used.

For the natural language generation, XL-Sum (Hasan et al., 2021) dataset was resorted to.

For responsible AI evaluation, Jigsaw (Ian Kivlichan, 2020) and WinoMT (Stanovsky et al., 2019) datasets were used.

In the next version, MEGAVERSE (Ahuja et al., 2023b) was distributed, an expanded version of MEGA multilingual evaluation benchmark. This benchmark was expanded to 22 datasets covering 81 languages.

## 2.2 Pretraining Corpus
The idea is that the construction of a diverse corpus would lead to a better LM [Carlini et al.,, 2021].

## **2. Related Work**
Producing benchmarks to evaluate language models in downstream tasks is a daunting endeavor. The more complex the task, the more difficult it is to produce quality data that can be used to train models in a fine-tuning approach and test their capabilities. While highly resourced languages, such as English, include quite elaborate benchmarks (Wang et al., 2018, 2019), few evaluation datasets are available for other, less-resourced languages.[

## 3.2.8 Phonetics and Phonology
This ALBA dimension aims to check to which extent models are capable of understanding structure and internal constraints of language, while assessing their sensitivity to abstract representation. Our dataset conveys the following evaluation spectra: vowels, consonants, diphthongs, hiatus, syllables classification, alliterations, tongue twisters, rhyme types, rhyming words, scansion, phonetic transcription, sounds repetition, and speech sounds classification.

## 7.4 MLLMs as Multilingual Evaluator
Evaluating MLLMs is a complex and resource-intensive task, particularly when evaluating performance across numerous languages, diverse tasks, and various domains (Mu et al., 2024a). Curating high-quality evaluation datasets demands significant resources, in terms of financial support and human annotators. To mitigate this, several studies have explored the use of MLLMs as evaluators for MLLMs, leveraging their capabilities to evaluate MLLMs in multilingual context (Hada et al., 2024b; a).

## **B.4 Emerging African Initiatives and Challenges**
It calls for a reevaluation of strategies aimed at improving language representation in AI.

