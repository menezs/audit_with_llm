## European Portuguese Benchmarks.
Evaluation benchmarks for pt-PT have been developed using a variety of approaches. Some benchmarks are derived via MT from English resources; for example, PORTULAN ExtraGLUE Osório et al. (2024) builds on the GLUE Wang et al. (2019) and SuperGLUE Wang et al. (2020), enabling Portuguese models to be evaluated on tasks originally designed for English. Other benchmarks are manually translated to preserve subtle linguistic distinctions.

## **4.4. Machine-translated tasks**
> 8Portuguese native speakers and fluent in English. 

28 

|**Hyper-parameter**|**Value**|**5.2.**<br>**Results**|
|---|---|---|
|r<br>alpha<br>dropout<br>batch size<br>learningrate<br>weight decay|8<br>32<br>0_._05<br>8<br>2_×_10_−_5<br>0_._05|The fne-tuning r<br>these models a<br>regarding these<br>Comparing th<br>variants (pt-PT <br>pt-BRvarianta|

## 1 Introduction
(2024); Norman et al. (2025), we propose a selection of eight linguistic dimensions to evaluate the linguistic quality of LLMs for European Portuguese (pt-PT): Language Variety, Culture-bound Semantics, Discourse Analysis, Word Plays, Syntax, Morphology, Lexicology, and Phonetics and Phonology (Figure 1).

## 4.4 Training from Scratch x Continued Pretraining
| Model | Starting | Tokens | Poeta | Training | 
|---|---|---|---|---|
| Weights | Trained | (NPM) | Dataset | |
| Curió 1.1B | TinyLlama 1T | 1T EN + 120B PT | 27.1 | ClassiCC-PT (1 epoch) | 
| Ours ( from scratch) | Scratch | 120B PT | 11.7 | ClassiCC-PT (1 epoch) | 
| Ours ( from scratch) | Scratch | 240B PT | 14.9 | ClassiCC-PT (2 epoch) | 
| Tucano 1.1B | Scratch | 250B PT | 14.9 | Gigaverbo (1.5 epochs) | 
| TinyLlama 1T | Scratch | 1T EN | 17.4 | SlimPajama - 1T tokens |

## Abstract
Experiments on a diverse set of models reveal performance variability across linguistic dimensions, highlighting the need for comprehensive, variety-sensitive benchmarks that support further development of tools in pt-PT111https://github.com/AMALIA-LLM/alba-benchmark.

ALBA: A European Portuguese Benchmark for 

Evaluating Language and Linguistic Dimensions in Generative LLMs

## **5.1. Set up**
prove this benchmark with manual curation of the datasets (in particular, the test sets) and expand it with new ones. Additionally, developing new datasets from scratch may better reflect the language and the cultures latent within language variants (which go well beyond European and Brazilian ones). Evolving these in a leaderboard would help foster research in the Portuguese language.

## 4.3 Comparison with Other Datasets
Finally, we compare our dataset with two other Portuguese corpora of similar size, emphasizing the differences in their construction processes and performance outcomes. Figure 5 illustrates the NPM performance across mC4, ClueWeb, and ClassiCC-PT. We also name the model trained on ClassiCC-PT Curió 1.1B 101010https://huggingface.co/ClassiCC-Corpus/Curio-1.1b.

## 2 Related Work
This section surveys key releases that inform the context and baselines for our work, focusing on models that either target Portuguese or include comprehensive Portuguese support within a multilingual framework. For further exposés on this topic, specifically where it comes to the developments tied to the field in Portuguese, we refer readers to the works of silva2025evaluationaiethicstools and Cruz-Castaneda_Amadeus_2025.

## References
- BRoverbs – measuring how much llms understand portuguese proverbs. External Links: 2509.08960, Link Cited by: §2.
- Apertus: democratizing open and compliant llms for global language environments. CoRR abs/2509.14233. External Links: Link, Document, 2509.14233 Cited by: Table 3.
- Language models are few-shot learners. In NeurIPS 2020, December 6-12, 2020, virtual, External Links: Link Cited by: §4.1.

## Abstract
Abstract. The performance of large language models (LLMs) is deeply influenced by the quality and composition of their training data. While much of the existing work has centered on English, there remains a gap in understanding how to construct effective training corpora for other languages. We explore scalable methods for building web-based corpora for LLMs. We apply them to build a new 120B token corpus in Portuguese that achieves competitive results to an industrial-grade corpus.

## F.1 Evaluations on Portuguese-Only Text
Table F.10 presents tokenization metrics on a corpus of 600,000 Portuguese words.

## **2. Related Work**
Still, MT has progressed notably over the last few years; it can, we believe, be used to produce datasets that are useful as a proxy in assessing the comparative merits of different (monolingual) language models. 

Following this trend, some works have leveraged MT to produce corpora in Portuguese (Carvalho et al., 2021; Sousa et al., 2021). We leverage stateof-the-art MT in producing Portuguese variants of

## I.4.2 Stage 1 (Warmup+Stable) Data Mixture
| Dataset | Subset | Size (Tokens) | Repetition | 
| GigaVerbo-v2 | Education Score 3 | 90B | 2 | 
| FineWeb-Edu | Education Score 3 | 88B | 1 | 
| FineMath | Education Score 3 | 24B | 1 | 
| Portuguese Subtotal | 180B (61%) | ||
| English Subtotal | 112B (39%) | ||
| Stage 1 Total | 292B | ||

## 1 Introduction
In this work, we focus on Portuguese, a language that remains underexplored in LLM research. Despite being the fifth most spoken language worldwide, Portuguese still has a limited amount of large-scale pretraining corpus. To address this, we investigate methods for constructing high-quality Portuguese corpora through large-scale web crawls from Common Crawl, applying various preprocessing and filtering techniques.

## References
- Nguyen et al., [2023] Nguyen, X.-P., Zhang, W., Li, X., Aljunied, M., Hu, Z., Shen, C., Chia, Y. K., Li, X., Wang, J., Tan, Q., et al. (2023). SeaLLMs: Large Language Models for Southeast Asia. arXiv preprint arXiv:2312.00738, pages 1–11.
- Nunes et al., [2023] Nunes, D., Primi, R., Pires, R., Lotufo, R., and Nogueira, R. (2023). Evaluating GPT-3.5 and GPT-4 Models on Brazilian University Admission Exams. arXiv preprint arXiv:2303.17003.

## 1 Introduction
- 
•
We introduce ClassiCC-PT, a large web corpus in Portuguese with 120B tokens. We demonstrate that our dataset is competitive with other industry-grade corpora of the same size [Overwijk et al.,, 2022]. 
- 
•
We analyze how various data processing techniques and selection strategies influence the performance of large language models (LLMs) during continued pretraining. 
- 
•

## I.4.3 Stage 2 (Stable) Data Mixture
| Dataset | Subset | Size (Tokens) | Repetition | 
| GigaVerbo-v2 | Education Score 4 | 28B | 2 | 
| GigaVerbo-v2 Synth | All | 10B | 2 | 
| FineWeb-Edu | Education Score 4 | 14B | 1 | 
| Cosmopedia v2 | All | 30B | 1 | 
| FineMath | Education Score 4 | 8B | 1 | 
| Big Reasoning Traces | All | 2B | 1 | 
| Math Meta Reasoning | All | 1B | 1 | 
| OpenScience | All | 9B | 1 | 
| Portuguese Subtotal | 76B (54%) | ||
| English Subtotal | 64B (46%) | ||
| Stage 2 Total | 140B | ||

## 1 Overview
- 
• 
Large-scale Portuguese corpus. A 320B-token cleaned corpus with rich educational and toxicity annotations (GigaVerbo-v2), plus 9.3B synthetic tokens for domain coverage (GigaVerbo-v2 Synth). 
- 
• 
Annotation and filtering models. Educational, toxicity, and instruction-quality classifiers trained from new auxiliary datasets and released for community use. 
- 
•

## 3.2.2 Culture-bound Semantics
The aim is to evaluate the model’s ability to go beyond the literal meaning and identify the underlying message behind popular expressions, idiomatic expressions and proverbs that are intrinsic to Portuguese culture and language, as well as testing its overall knowledge of these expressions.

## 5 Conclusions
This study presented the creation, processing, and evaluation of a large-scale Portuguese dataset for training language models. Starting from the CommonCrawl corpus, we showed that a simple method can produce a dataset that competes with industry-standard corpora.

