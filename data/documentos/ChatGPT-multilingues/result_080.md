## H.2.2 Optimizations
We implement several optimization techniques to maximize training efficiency:

## **6.2 Limitations of Web Scraping in LLM Training**
Polls and other forms of digital interaction in these settings may provide valuable linguistic data that is currently underutilized. Training data should therefore be sourced differently, adapting to these local digital behaviors while also building upon the innovative approaches already being employed by initiatives like Lelapa AI, Masakhane, and collaborations such as UlizaLlama (Jacaranda Health, 2023). This approach is exemplified in the work of Adelani et al. 2023.

## Abstract
Abstract. The performance of large language models (LLMs) is deeply influenced by the quality and composition of their training data. While much of the existing work has centered on English, there remains a gap in understanding how to construct effective training corpora for other languages. We explore scalable methods for building web-based corpora for LLMs. We apply them to build a new 120B token corpus in Portuguese that achieves competitive results to an industrial-grade corpus.

## 6.4.1 Adaptation to New Languages
For instance, Cui et al. (2023c) aimed to extend English-based LLMs to Chinese. To enhance the efficiency of MLLMs in encoding and decoding Chinese text, they trained an additional tokenizer on Chinese corpora before conducting continual pre-training, expanding the original vocabulary of MLLMs.

## 2.1 Language Specialization
A parallel line of research has explored language specialization, that is, adapting or training models to excel in a particular language rather than a topical domain.

## References
- PORTULAN ExtraGLUE datasets and models: kick-starting a benchmark for the neural processing of Portuguese. In Workshop on Building and Using Comparable Corpora (BUCC) @ LREC-COLING 2024, P. Zweigenbaum, R. Rapp, and S. Sharoff (Eds.), pp. 24–34. External Links: Link Cited by: §2.
- Broken words, broken performance: effect of tokenization on performance of llms. External Links: 2512.21933, Link Cited by: §3.2.4.

## H.2 Software Stack: the Foundry
Datasets (lhoest-etal-2021-datasets): Provides efficient data loading and processing for large-scale corpora, with support for streaming, memory-mapped access, and distributed caching. We use Datasets extensively for managing training data and evaluation benchmarks. 
- 
• 
SentencePiece (kudo2018sentencepiece): Implements unsupervised text tokenization with efficient training on large corpora. 
- 
•

## F.2 Evaluation on Mixed-Language Text
To assess tokenizer performance on our intended pretraining mixture, we evaluated all tokenizers on a mixed corpus of 600,000 words comprising Portuguese, English, and code snippets in proportions representative of our training data. Results are presented in Table F.11.

## 5.3 Results Analysis
This contrast in performance may be attributed to the way LLMs process natural language, specifically the segmentation of words into tokens. Although tokenization can enhance performance on tasks involving syntax and grammatical structures Choudhary et al. (2025); Waldis et al. (2024); Warstadt et al. (2023), it can adversely affect others, such as word insertion and retrieval, as well as character counting, insertion, and deletion Shin and Kaneko (2024).

## 4.1 Training Procedure
We trained our tokenizer using the SentencePiece library (kudo2018sentencepiece), an unsupervised text tokenizer that enables purely end-to-end systems without language-specific pre- or post-processing. SentencePiece is implemented in C++ with multi-threaded training support, allowing efficient processing of large-scale corpora. We constructed a training corpus with a 40-40-20 mixture of Portuguese, English, and code:

## **3.1 Language Selection**
Fourth, we used the eigenvector centrality of Wikipedia articles, tweets, and book translations (Ronen et al., 2014) as proxies for the internet influence and thus 

the resource availability of a given language, particularly for self-supervised pretraining applications, and we chose languages spanning the breadth of resource availability. Fifth, we examined the script of each language, seeking to increase script diversity to drive experimentation in tokenization and normalization.

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
O documento indica que o LLM foi treinado com estratégias de modelação de linguagem e ajuste de instruções. **“Um desafio fundamental no desenvolvimento deste modelo foi a falta de ‘benchmarks’ [referências] para monitorizar o progresso do desempenho do modelo”**, é apontado no relatório.

## **6.1 Proposed Solutions**
3. Collaborative Data Sharing and Local Digital Spaces: Partnerships between AI developers and local digital initiatives can unlock valuable linguistic data currently siloed in community-specific platforms. This approach not only enriches training datasets but also empowers local communities in shaping AI development. The development of AFRIMTE, a human evaluation dataset for 13 typologically diverse African languages, exemplifies this approach (Adelani et al., 2023).

## 4 Tokenization
As previously noted in prior work (finardi2021berta; larcher2023cabrita; correa2024teenytinyllama), the efficiency of a tokenization scheme in compressing a given language directly affects the training cost of the corresponding language model. A tokenizer specifically tailored to a target domain can significantly reduce the number of tokens required to encode text (larcher2023cabrita; correa2024teenytinyllama), thereby reducing training time, inference latency, and computational costs.

## 4 Tokenization
Building on our previous experience with Portuguese-only tokenizers, we extended our focus to include a multilingual mixture of Portuguese, English, and code. This decision was motivated by our training mixture, which incorporates high-quality English and code data alongside Portuguese content (see Section 7). An efficient tokenizer that handles all three domains enables us to leverage these resources without introducing data outside our tokenizer’s domain.

## 7.4 Training Recipe
Throughout all stages, we maintain a Portuguese-dominant mixture (63% overall) and supplement with high-quality English educational content (FineWeb-Edu (penedo2024finewebdatasetsdecantingweb), FineMath), synthetic data (Cosmopedia-v2 (allal2024cosmopedia), GigaVerbo-v2 Synth), and reasoning-focused datasets (OpenScience, Big Reasoning Traces, Math Meta Reasoning Filtered). The total training volume is approximately 408 billion tokens, distributed across 195,000 optimization steps.

## **2 Related Work**
Some tasks, such as Named Entity Recognition (NER) or translation, lend themselves to mining existing corpora (Tiedemann, 2012; Pan et al., 2017; Hu et al., 2020), while others such as NLU, the focus here, require the creation of new data and schema-specific annotations. Beyond the cost, even identifying a sufficient number of speakers for data generation and quality control can be difficult.

## Contents
- 1 Overview
- 2 Related Work
- 3 Pretraining Data
- 4 Tokenization
- 5 Evaluation Framework
- 6 Training Infrastructure
- 7 Pretraining
- 8 Continual Pretraining
- 9 Post-Training
- 10 Resource Consumption
- 11 Conclusion
- References
- A LLM Judge Prompts
- B Educational and Toxicity Annotators: Details
- C GigaVerbo-v2: Details and Statistics
- D GigaVerbo-v2 Synth: Details and Statistics
- E Data Ablation Study: Details
- F Tokenization: Details
- G Evaluation Framework: Details

## 2 Taxonomy and Roadmap
In terms of pre-training objectives, MLLMs use similar techniques to monolingual models, such as masked language modeling, but also explore novel objectives like translation language modeling to enhance cross-lingual abilities.

## 7.6 Toward Continual Pretraining
To bridge this capability gap, continual pretraining—adapting larger multilingual base models to Portuguese using our curated datasets—represents a promising direction for future work. This approach has been extensively explored in the Portuguese NLP literature (Pires_2023; almeida2024sabia2newgenerationportuguese; almeida2025buildinghighqualitydatasetsportuguese), though with varying degrees of success.

