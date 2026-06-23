## 4.2 Evaluation Results
We evaluated our tokenizer alongside several recent multilingual and Portuguese-adapted models on a corpus of 600,000 Portuguese words. Table 1 presents a summary of key results. Our Tucano 2 tokenizer achieves the lowest fertility (1.51) and highest compression efficiency (2.88 characters per token), outperforming all compared tokenizers. Detailed evaluation results on mixed (Portuguese, English, and code) data, as well as compute cost estimates based on fertility values, are provided in Appendix F.

## Abstract
Abstract. The performance of large language models (LLMs) is deeply influenced by the quality and composition of their training data. While much of the existing work has centered on English, there remains a gap in understanding how to construct effective training corpora for other languages. We explore scalable methods for building web-based corpora for LLMs. We apply them to build a new 120B token corpus in Portuguese that achieves competitive results to an industrial-grade corpus.

## 7.6 Toward Continual Pretraining
To bridge this capability gap, continual pretraining—adapting larger multilingual base models to Portuguese using our curated datasets—represents a promising direction for future work. This approach has been extensively explored in the Portuguese NLP literature (Pires_2023; almeida2024sabia2newgenerationportuguese; almeida2025buildinghighqualitydatasetsportuguese), though with varying degrees of success.

## 2.4 Continued Pretraining
This approach has gained popularity, being employed in specializing models in code [Roziere et al.,, 2023], medicine [Labrak et al.,, 2024; Chen et al.,, 2023] and law [Colombo et al.,, 2024; Wu et al.,, 2023].

Such specialization also occurs at language level. In special in the Portuguese context, Sabiá [Pires et al.,, 2023] showed that is possible to have considerable gains with a fraction of the computational resources using such strategy.

## 3 Pretraining Data
A high-quality pretraining corpus is foundational to effective language model development. In our prior work with Tucano, we introduced GigaVerbo, a large-scale Portuguese text corpus comprising over 200 billion tokens across 145 million documents (correa2025tucanoadvancingneuraltext).

## European Portuguese Benchmarks.
While translation enables rapid expansion of benchmarks across languages, many linguistic phenomena do not transfer cleanly, potentially compromising evaluation validity. This limitation has motivated the creation of resources designed natively in Portuguese. ALBA addresses this challenge by covering multiple linguistic dimensions and being developed entirely in pt-PT from the outset.

## References
- Gemma 2: improving open language models at a practical size. CoRR abs/2408.00118. External Links: Link, Document, 2408.00118 Cited by: Table 3.
- Advancing generative AI for portuguese with open decoder gervásio PT. CoRR abs/2402.18766. External Links: Link, Document, 2402.18766 Cited by: Table 3.
- Large language models lack understanding of character composition of words. External Links: 2405.11357, Link Cited by: §3.2.4, §5.3, §5.3.

## 1 Introduction
In this work, we focus on Portuguese, a language that remains underexplored in LLM research. Despite being the fifth most spoken language worldwide, Portuguese still has a limited amount of large-scale pretraining corpus. To address this, we investigate methods for constructing high-quality Portuguese corpora through large-scale web crawls from Common Crawl, applying various preprocessing and filtering techniques.

## 5.3 Results Analysis
This contrast in performance may be attributed to the way LLMs process natural language, specifically the segmentation of words into tokens. Although tokenization can enhance performance on tasks involving syntax and grammatical structures Choudhary et al. (2025); Waldis et al. (2024); Warstadt et al. (2023), it can adversely affect others, such as word insertion and retrieval, as well as character counting, insertion, and deletion Shin and Kaneko (2024).

## 8.1 Motivation
Continual pretraining offers a pragmatic alternative: by adapting strong multilingual base models to the target domain, one can leverage the rich representations already learned during large-scale pretraining while focusing adaptation effort on Portuguese (ke2023continualpretraininglanguagemodels).

## References
- BRoverbs – measuring how much llms understand portuguese proverbs. External Links: 2509.08960, Link Cited by: §2.
- Apertus: democratizing open and compliant llms for global language environments. CoRR abs/2509.14233. External Links: Link, Document, 2509.14233 Cited by: Table 3.
- Language models are few-shot learners. In NeurIPS 2020, December 6-12, 2020, virtual, External Links: Link Cited by: §4.1.

## 2.1 Language Specialization
Several recent studies have focused on developing specialized language models for Portuguese at varying scales [Souza et al.,, 2020; Santos et al.,, 2024; Rodrigues et al.,, 2023; Lopes et al.,, 2024]. The Sabia models (7B and 65B) are based on Llama 7B and 65B, respectively, and are further trained on 10 billion tokens from ClueWeb-A, resulting in substantial performance gains.

## 1 Introduction
(2024); Norman et al. (2025), we propose a selection of eight linguistic dimensions to evaluate the linguistic quality of LLMs for European Portuguese (pt-PT): Language Variety, Culture-bound Semantics, Discourse Analysis, Word Plays, Syntax, Morphology, Lexicology, and Phonetics and Phonology (Figure 1).

## 4.1 Training Procedure
We trained our tokenizer using the SentencePiece library (kudo2018sentencepiece), an unsupervised text tokenizer that enables purely end-to-end systems without language-specific pre- or post-processing. SentencePiece is implemented in C++ with multi-threaded training support, allowing efficient processing of large-scale corpora. We constructed a training corpus with a 40-40-20 mixture of Portuguese, English, and code:

## 4.2 Evaluation Results
To assess tokenizer quality, we employ two standard metrics (rust2021goodtokenizermonolingualperformance):

- 
• 
Subword Fertility (SF): The average number of tokens per word. Lower values indicate more efficient encoding, with a theoretical minimum of 1.0 (each word is a single token). 
- 
• 
Proportion of Continued Words (PCW): The ratio of words encoded with two or more tokens. Lower values indicate less aggressive word splitting.

## Appendix F Tokenization: Details
This section provides detailed evaluation results for our tokenizer across multiple configurations, including comparisons with contemporary multilingual and Portuguese-adapted models.

## F.2 Evaluation on Mixed-Language Text
To assess tokenizer performance on our intended pretraining mixture, we evaluated all tokenizers on a mixed corpus of 600,000 words comprising Portuguese, English, and code snippets in proportions representative of our training data. Results are presented in Table F.11.

## 1 Introduction
- 
•
We introduce ClassiCC-PT, a large web corpus in Portuguese with 120B tokens. We demonstrate that our dataset is competitive with other industry-grade corpora of the same size [Overwijk et al.,, 2022]. 
- 
•
We analyze how various data processing techniques and selection strategies influence the performance of large language models (LLMs) during continued pretraining. 
- 
•

## References
- Raffel et al., [2020] Raffel, C., Shazeer, N., Roberts, A., Lee, K., Narang, S., Matena, M., Zhou, Y., Li, W., and Liu, P. J. (2020). Exploring the Limits of Transfer Learning with a Unified Text-to-text Transformer. The Journal of Machine Learning Research, 21(140):5485–5551.
- Real et al., [2020] Real, L., Fonseca, E., and Gonçalo Oliveira, H. (2020). The ASSIN 2 Shared Task: A Quick Overview. In Computational Processing of the Portuguese Language: 14th International Conference, pages 406–412. Springer.

## References
- PORTULAN ExtraGLUE datasets and models: kick-starting a benchmark for the neural processing of Portuguese. In Workshop on Building and Using Comparable Corpora (BUCC) @ LREC-COLING 2024, P. Zweigenbaum, R. Rapp, and S. Sharoff (Eds.), pp. 24–34. External Links: Link Cited by: §2.
- Broken words, broken performance: effect of tokenization on performance of llms. External Links: 2512.21933, Link Cited by: §3.2.4.

