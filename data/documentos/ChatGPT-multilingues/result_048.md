## 1 Introduction
In this work, we focus on Portuguese, a language that remains underexplored in LLM research. Despite being the fifth most spoken language worldwide, Portuguese still has a limited amount of large-scale pretraining corpus. To address this, we investigate methods for constructing high-quality Portuguese corpora through large-scale web crawls from Common Crawl, applying various preprocessing and filtering techniques.

## 1 Introduction
European Portuguese (pt-PT) exemplifies this issue, as data is overwhelmingly dominated by Brazilian Portuguese (pt-BR), leading to systematic biases in which pt-PT is frequently conflated with pt-BR during both training and evaluation. As a result, various assessments provide only a partial, and often misleading, picture of LLM capabilities for the pt-PT variety.

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
Neste relatório, “apresentamos um LLM que prioriza a língua portuguesa europeia e o seu contexto cultural”, lê-se no documento, q**ue refere que o Amália utiliza dados do arquivo.pt e dados pós-treino preparados especificamente para o português europeu.**

## 1 Introduction
- 
•
We introduce ClassiCC-PT, a large web corpus in Portuguese with 120B tokens. We demonstrate that our dataset is competitive with other industry-grade corpora of the same size [Overwijk et al.,, 2022]. 
- 
•
We analyze how various data processing techniques and selection strategies influence the performance of large language models (LLMs) during continued pretraining. 
- 
•

## 5.1 Data Curation
To enhance the safety of pre-training data, documents containing unsafe content must be filtered out. Like quality filters, safety filters are composed of manually designed heuristic rules and machine learned filters, targeting, for instance, personally identifiable information (PII), toxicity or unwanted words or domains (Young et al., 2024; Cai et al., 2024; Bai et al., 2023b; Touvron et al., 2023d; Team et al., 2024).

## **Abstract**
Large language models (LLMs) have become the backbone of modern natural language processing but pose privacy concerns about leaking sensitive training data. Membership inference attacks (MIAs), which aim to infer whether a sample is included in a model’s training dataset, can serve as a foundation for broader privacy threats. Existing defenses designed for traditional classification models do not account for the sequential nature of text data.

## 3.1 Dataset
The methodology adopted in this work focuses on designing and evaluating a pipeline for constructing non-English text corpora, with Portuguese being our case study. The initial phase involves processing data obtained from a Common Crawl (CC) snapshot, followed by filtering and recovering relevant web pages, specifically those in Portuguese.

## Abstract
As Large Language Models (LLMs) expand across multilingual domains, evaluating their performance in under-represented languages becomes increasingly important. European Portuguese (pt-PT) is particularly affected, as existing training data and benchmarks are mainly in Brazilian Portuguese (pt-BR).

## **1 Introduction**
Large language models (LLMs) have become the foundation of modern natural language processing with a wide range of applications in various domains (Chang et al., 2024). The rapidly increasing deployment of LLMs raises serious concerns about data privacy (Yao et al., 2024). LLMs have been shown to memorize the training data which can be later extracted by adversaries (Carlini et al., 2023). Membership inference attacks 

> *Corresponding author: ruixuan.liu2@emory.edu

## **2.3 Defenses Against MIAs**
Other defenses which leverage adversarial training (Nasr et al., 2018) or ensemble architecture of models (Tang et al., 2022) are infeasible for LLMs due to the expensive computing cost. 

Generally, in the context of LLMs, there are still limited number of works on defense mechanisms against MIAs and memorization. There are two main approaches: sanitizing training data and differential privacy (DP). Pilán et al. (2022) propose a practical method to protect Personally Identifi- 

22873

## CrawlPT.
The preprocessing pipeline includes tokenization, language filtering, and extensive document-level deduplication. CrawlPT was used to train RoBERTaLexPT-base and RoBERTaCrawlPT-base. Additionally, the authors released LegalPT, a legal-domain dataset comprising more than 24 million documents aggregated from publicly available Portuguese-language legal data. All resources are openly available on Hugging Face.

## Abstract
Abstract. The performance of large language models (LLMs) is deeply influenced by the quality and composition of their training data. While much of the existing work has centered on English, there remains a gap in understanding how to construct effective training corpora for other languages. We explore scalable methods for building web-based corpora for LLMs. We apply them to build a new 120B token corpus in Portuguese that achieves competitive results to an industrial-grade corpus.

## **1 Introduction**
Even though the classic differentially private (DP) training algorithm (Abadi et al., 2016) provides a strong defense, this approach comes at the inevitable cost of increased computation and reduced utility (Li et al., 2022a; Bu et al., 2023b), which may not be desirable when the model trainer serves as the defender.

## **Abstract**
As a result, they either require significant computational resources or fail to effectively mitigate privacy risks in LLMs. In this work, we propose DuoLearn, a lightweight yet effective empirical privacy defense for protecting training data of language models by leveraging token-specific characteristics. By analyzing token dynamics during training, we propose a token selection strategy that categorizes tokens into hard tokens for learning and memorized tokens for unlearning.

## **1 Introduction**
- We empirically demonstrate the effectiveness of the proposed defense mechanism across various LLM architectures and datasets. Our results show that our defense mechanism can provide robust privacy protection against MIAs with minimal degradation on language modeling performance.

## 3.2.5 Final Data Composition
Given that toxicity is a challenging issue in Portuguese web data, we retained the filtered documents as a separate subset (excluded) within our corpus, which may be valuable for future research on toxicity detection and mitigation in Portuguese NLP. The main subset (default) contains the final curated corpus used for model pretraining.

## **References**
- Andrew Lowy, Zhuohang Li, Jing Liu, Toshiaki KoikeAkino, Kieran Parsons, and Ye Wang. 2024. Why does differential privacy with large epsilon defend against practical membership inference attacks? _Preprint_ , arXiv:2402.09540. 

- Nils Lukas, Ahmed Salem, Robert Sim, Shruti Tople, Lukas Wutschitz, and Santiago Zanella-Beguelin. 2023. Analyzing Leakage of Personally Identifiable Information in Language Models . In _2023 IEEE Symposium on Security and Privacy (SP)_ , pages 346– 363. 

22882

## 3.2 Selective Translation
This can lead to corrupted data that loses its functional integrity, rendering it less effective or even counterproductive for training LLMs on tasks requiring precise understanding of such structured or technical content.

## References
- PORTULAN ExtraGLUE datasets and models: kick-starting a benchmark for the neural processing of Portuguese. In Workshop on Building and Using Comparable Corpora (BUCC) @ LREC-COLING 2024, P. Zweigenbaum, R. Rapp, and S. Sharoff (Eds.), pp. 24–34. External Links: Link Cited by: §2.
- Broken words, broken performance: effect of tokenization on performance of llms. External Links: 2512.21933, Link Cited by: §3.2.4.

## **References**
- Sang Michael Xie, Hieu Pham, Xuanyi Dong, Nan Du, Hanxiao Liu, Yifeng Lu, Percy Liang, Quoc V Le, Tengyu Ma, and Adams Wei Yu. 2023. Doremi: Optimizing data mixtures speeds up language model pretraining. In _Thirty-seventh Conference on Neural Information Processing Systems_ . 

- Yifan Yao, Jinhao Duan, Kaidi Xu, Yuanfang Cai, Zhibo Sun, and Yue Zhang. 2024. A survey on large language model (llm) security and privacy: The good, the bad, and the ugly. _High-Confidence Computing_ , 4(2):100211.

