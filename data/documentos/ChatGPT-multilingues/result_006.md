## 6 Conclusion
In summary, ALBA provides a language attuned framework to measure proficiency in linguistic-related tasks in pt-PT. Future work should expand these capabilities to additional under-represented languages and linguistic phenomena, enhancing its coverage, relevance, and utility.

## European Portuguese Benchmarks.
BATS-PT Oliveira et al. (2024) is a manual translation of the lexicographic portion of the Bigger Analogy Test Set (BATS) Gladkova et al. (2016), supporting analogical reasoning while retaining language-specific nuances. In parallel, several resources are conceived directly in Portuguese, either by adapting native texts or focusing on specific tasks.

## 3 ALBA Benchmark Dataset
When designing a benchmark for evaluating pt-PT, it is essential to capture the subtle nuances of the language. This creates an opportunity to tailor the benchmark specifically to pt-PT, considering both linguistic and cultural dimensions.

## 6 Conclusion
In this work, we introduced ALBA, a linguistically grounded benchmark for pt-PT that encompasses structural, semantic, cultural, and variety-sensitive aspects of the language. Unlike previous benchmarks, ALBA broadens the scope of tasks to provide a more comprehensive evaluation of language generation and linguistic competence. ALBA includes eight linguistic dimensions and 800 expert-crafted questions, supported by a validated LLM-as-Judge framework.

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

## Abstract
To address this, we introduce ALBA, a linguistically grounded benchmark designed from the ground up to assess LLM proficiency in linguistic-related tasks in pt-PT across eight linguistic dimensions, including Language Variety, Culture-bound Semantics, Discourse Analysis, Word Plays, Syntax, Morphology, Lexicology, and Phonetics and Phonology. ALBA is manually constructed by language experts and paired with an LLM-as-a-judge framework for scalable evaluation of pt-PT generated language.

## European Portuguese Benchmarks.
Evaluation benchmarks for pt-PT have been developed using a variety of approaches. Some benchmarks are derived via MT from English resources; for example, PORTULAN ExtraGLUE Osório et al. (2024) builds on the GLUE Wang et al. (2019) and SuperGLUE Wang et al. (2020), enabling Portuguese models to be evaluated on tasks originally designed for English. Other benchmarks are manually translated to preserve subtle linguistic distinctions.

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
Para mitigar esta limitação, “utilizámos exames nacionais PT-PT, criámos um ‘benchmark’ linguístico e traduzimos vários conjuntos de dados” com um modelo de tradução automática (MT) dedicado de alta qualidade. “A avaliação mostrou que o Amália supera todos os modelos de código aberto anteriores no PT-PT e muitos modelos ‘open-weight’ [que partilham os pesos (parâmetros treinados)]”, conclui o relatório técnico.

## **4.4. Machine-translated tasks**
Comparing the empirical results between the two variants (pt-PT and pt-BR), we observe that the pt-BR variant achieves better scores than the ptPT variant in seven tasks (SST-2, MRPC, STS-B, RTE, WNLI, CB, and BoolQ), while the pt-PT variant has better scores in three tasks (QNLI, MultiRC, and CoPA). It is worth noting, however, that the differences are marginal in most cases. The larger discrepancies are observed for the WNLI, BoolQ and CoPA tasks.

## 1 Introduction
Facing the need to assess LLMs’ generative quality in pt-PT, we introduce ALBA (Automated Linguistics Benchmark for baseline Assessment), a benchmark manually created by domain experts that departs from standard binary/multiple-choice evaluation in favor of text generation in order to engage with language on multiple levels. In this work, inspired by the efforts done in other low-resource languages facing similar challenges Kim et al.

## 1 Introduction
Second, due to the under-representation of pt-PT data, most models frequently default to pt-BR lexical, morphological, or syntactic patterns, producing outputs that lack pt-PT linguistic authenticity Piot et al. (2025); Lopes et al. (2024); Riley et al. (2023); González et al. (2026).

## 3.1 Methodology
Given the breadth of linguistics, priority was given to domains most relevant to LLM evaluation in pt-PT. In particular, ALBA is structured around eight core linguistic dimensions, carefully selected by language experts to capture essential aspects of the language. These dimensions encompass a broad range of linguistic capabilities: Language Variety, Culture-bound Semantics, Discourse Analysis, Word Plays, Syntax, Morphology, Lexicology, and Phonetics and Phonology.

## **4.4. Machine-translated tasks**
We can also compare the results with those available for a subset of tasks and the current state-ofthe-art Albertina models, as reported in Rodrigues et al. (2023). For the pt-PT variant: in MRPC we obtain 0.8969 accuracy compared to 0.9171 in the original 900M Albertina model; in STS-B we obtain a Pearson correlation of 0.8905 compared to Albertina’s 0.8801; in RTE we obtain 0.7870 accuracy against .8339; and in WNLI we obtain 0.6197 accuracy against 0.4225.

## 1 Introduction
By moving beyond machine translation-based datasets, ALBA offers a linguistically faithful and variety-aware framework that advances the assessment of LLM proficiency in linguistic-related tasks in pt-PT.

## 5.3 Results Analysis
The results in ALBA further substantiate previously reported discrepancies in the linguistic performance of LLMs, extending prior findings from linguistic benchmarks to the context of pt-PT.

## Abstract
Experiments on a diverse set of models reveal performance variability across linguistic dimensions, highlighting the need for comprehensive, variety-sensitive benchmarks that support further development of tools in pt-PT111https://github.com/AMALIA-LLM/alba-benchmark.

ALBA: A European Portuguese Benchmark for 

Evaluating Language and Linguistic Dimensions in Generative LLMs

## 2 Taxonomy and Roadmap
Finally, it addresses specialized tuning techniques for the enhancement of specific multilingual capabilities.

## Model Selection.
| Model | ALBA | 
 | 
 | 
 | 
 | Syntax | Morphology | Lexicology | 
 | ||||||||||
| Fully open models | |||||||||||||||||||
| OLMo 2-7B OLMo et al. (2025) | 16.9 | 9.5 | 9.5 | 43.3 | 4.0 | 24.5 | 26.0 | 14.0 | 4.8 | ||||||||||
| Salamandra-7B Gonzalez-Agirre et al. (2025) | 27.4 | 27.8 | 30.5 | 52.8 | 4.8 | 26.5 | 36.3 | 29.3 | 11.5 | ||||||||||
| EuroLLM-9B Martins et al. (2024) | 38.5 | 41.0 | 40.0 | 67.0 | 11.3 | 43.3 | 44.0 | 47.5 | 13.8 | ||||||||||

## European Portuguese Benchmarks.
While translation enables rapid expansion of benchmarks across languages, many linguistic phenomena do not transfer cleanly, potentially compromising evaluation validity. This limitation has motivated the creation of resources designed natively in Portuguese. ALBA addresses this challenge by covering multiple linguistic dimensions and being developed entirely in pt-PT from the outset.

## Prompt Language.
We tested prompts written in pt-PT and English (EN) to evaluate whether native-language prompting improves judgment accuracy for pt-PT content.

