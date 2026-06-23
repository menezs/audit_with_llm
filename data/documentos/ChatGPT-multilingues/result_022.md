## References
*CoRR*, abs/2304.08177, 2023c. doi: 10.48550/ARXIV.2304.08177. URL https://doi.org/10.48550/arXiv.2304.08177.
- 
Dai et al. (2024)
Damai Dai, Chengqi Deng, Chenggang Zhao, RX Xu, Huazuo Gao, Deli Chen, Jiashi Li, Wangding Zeng, Xingkai Yu, Y Wu, et al.
Deepseekmoe: Towards ultimate expert specialization in mixture-of-experts language models.
*arXiv preprint arXiv:2401.06066*, 2024.
- 
de Varda & Marelli (2024)
Andrea Gregor de Varda and Marco Marelli.

## 9.1 MLLMs for Biology and Medicine
Ming-MOE (Liao et al., 2024), a novel Mixture-of-Expert-based medical large language model designed to manage diverse and complex medical tasks without requiring task-specific annotations, thus enhancing its usability across extensive datasets.

DoctorGLM (Xiong et al., 2023) is a Chinese medical inquiry model based on ChatGLM-6B. It is pre-trained using various techniques on a collected Chinese medical dialogue database.

## 1 Introduction
To improve the training efficiency of models on massive multilingual data, innovative training objectives and architectures have been continuously proposed, such as the denoising autoencoding of XLM-R (Conneau et al., 2020a) and the multitask architecture of mT5 (Xue et al., 2021), just to mention a couple of examples, among countless others.

## 8.4 Data Mixtures
Unlike the multilingual mixtures used during from-scratch pretraining, continual pretraining employs purely Portuguese data. This deliberate shift maximizes Portuguese-specific adaptation within the constrained compute budget. Each mixture combines curated web text from GigaVerbo-v2 (education score 4) with synthetic data from GigaVerbo-v2 Synth, maintaining a web-to-synthetic ratio of approximately 60:40 for the 0.5B and 3.7B models and 70:30 for the 1.5B model.

## Stage 2 (Stable):
60,000 steps, 140B tokens. The learning rate remains stable at the peak value. The mixture becomes more diverse: 54% Portuguese web text (GigaVerbo-v2, education score 4, repeated 2), 14% Portuguese synthetic data (GigaVerbo-v2 Synth, repeated 2), 21% English synthetic data (Cosmopedia-v2), 10% English educational content (FineWeb-Edu), 8% reasoning traces (OpenScience, Big Reasoning Traces, Math Meta Reasoning), and 5% mathematical content (FineMath).

## 7.4 Training Recipe
Throughout all stages, we maintain a Portuguese-dominant mixture (63% overall) and supplement with high-quality English educational content (FineWeb-Edu (penedo2024finewebdatasetsdecantingweb), FineMath), synthetic data (Cosmopedia-v2 (allal2024cosmopedia), GigaVerbo-v2 Synth), and reasoning-focused datasets (OpenScience, Big Reasoning Traces, Math Meta Reasoning Filtered). The total training volume is approximately 408 billion tokens, distributed across 195,000 optimization steps.

## 3.1.2 From HTML to Text
In the result section, we will discuss the impact of each processing step. Our final dataset comprises 125 billion Portuguese tokens, comparable to other major open-source Portuguese corpora, such as mC4 [Xue,, 2020] (160 billion tokens), ClueWeb22-A [Overwijk et al.,, 2022], which contains approximately 100 billion tokens, and Gigaverbo [Corrêa et al.,, 2024], which contains 130 billion unique tokens.

## J.3 Data Mixture
Table J.37 details the data composition for each continual pretraining run. All mixtures are purely Portuguese, combining curated web text from GigaVerbo-v2 (filtered by education score) with synthetic augmentations from GigaVerbo-v2 Synth. This deliberate shift from the multilingual mixtures used during from-scratch pretraining is intended to maximize Portuguese-specific adaptation within a constrained compute budget.

## 3.1 Dense Transformer
Following the subsequent success of GPT models (Brown et al., 2020a; Ouyang et al., 2022a), the preferred approach shifted to the decoder-only model, which excel in generation tasks. Useful pre-training of these models involves training with a substantial number of parameters, say over 7 billion, on a massive amount of tokens, over 1 trillion. This process requires extensive GPU memory and time, which represents a significant cost.

## 4 Tokenization
Building on our previous experience with Portuguese-only tokenizers, we extended our focus to include a multilingual mixture of Portuguese, English, and code. This decision was motivated by our training mixture, which incorporates high-quality English and code data alongside Portuguese content (see Section 7). An efficient tokenizer that handles all three domains enables us to leverage these resources without introducing data outside our tokenizer’s domain.

## 3 Pretraining Data
A high-quality pretraining corpus is foundational to effective language model development. In our prior work with Tucano, we introduced GigaVerbo, a large-scale Portuguese text corpus comprising over 200 billion tokens across 145 million documents (correa2025tucanoadvancingneuraltext).

## Abstract
Abstract. The performance of large language models (LLMs) is deeply influenced by the quality and composition of their training data. While much of the existing work has centered on English, there remains a gap in understanding how to construct effective training corpora for other languages. We explore scalable methods for building web-based corpora for LLMs. We apply them to build a new 120B token corpus in Portuguese that achieves competitive results to an industrial-grade corpus.

## References
- Gemma 2: improving open language models at a practical size. CoRR abs/2408.00118. External Links: Link, Document, 2408.00118 Cited by: Table 3.
- Advancing generative AI for portuguese with open decoder gervásio PT. CoRR abs/2402.18766. External Links: Link, Document, 2402.18766 Cited by: Table 3.
- Large language models lack understanding of character composition of words. External Links: 2405.11357, Link Cited by: §3.2.4, §5.3, §5.3.

## 2.1 Language Specialization
Tucano Corrêa et al., [2024] introduces models with up to 2.4 billion parameters, leveraging Gigaverbo, a mixture of datasets refined using custom classifiers. This work presents Curió 1.1B, a model trained on 120 billion unique tokens. Curió operates at a scale comparable to Tucano but is initialized from TinyLlama 1T [Zhang et al.,, 2024] rather than being trained from scratch.

## 7.6 Toward Continual Pretraining
To bridge this capability gap, continual pretraining—adapting larger multilingual base models to Portuguese using our curated datasets—represents a promising direction for future work. This approach has been extensively explored in the Portuguese NLP literature (Pires_2023; almeida2024sabia2newgenerationportuguese; almeida2025buildinghighqualitydatasetsportuguese), though with varying degrees of success.

## 1 Overview
However, the open-weight multilingual landscape has evolved dramatically, and achieving performance on par with current state-of-the-art multilingual LLMs—such as Qwen3 (yang2025qwen3)—has become increasingly challenging, prompting us to rethink and redesign our approaches to developing language models tailored to specific linguistic domains.

## 2.1 Language Specialization
While most LLM development has focused on English, due to its abundant resources and research attention, several studies have shown that specializing models in a target language can yield substantial performance gains, particularly on benchmarks in that language [Gogoulou et al.,, 2024; Almeida et al.,, 2024; Abonizio et al.,, 2024; Pipatanakul et al.,, 2023; Bai et al.,, 2023; Martins et al.,, 2024; Nguyen et al.,, 2023].

## 11 Conclusion
In this work, we presented Tucano 2, a fully open suite of Portuguese large language models spanning 0.5B to 3.5B parameters, accompanied by the complete stack of artifacts required for reproducible development: large-scale pretraining corpora (GigaVerbo-v2, GigaVerbo-v2 Synth), annotation and filtering models, supervised fine-tuning and preference datasets (GigaVerbo-v2 SFT, GigaVerbo-v2 Preferences), a Portuguese evaluation suite, and all training recipes and code—released under permissive licenses.

## 3 Pretraining Data
At the time of its release, GigaVerbo was among the largest openly available Portuguese text corpora, alongside other notable efforts such as ClassiCC-PT (almeida2025buildinghighqualitydatasetsportuguese), Jabuticaba (Cruz-Castaneda_Amadeus_2025), and CrawlPT (garcia2024crawlptlargescalecleanedportugueseweb).

## 9.3 Training Configuration
Each base model (0.5B, 1.5B, 3.7B) was used to produce two chat variants:

- 
• 
Instruct: trained on the full multi-task GigaVerbo-v2 SFT mixture + the non-reasoning part of GigaVerbo-v2 Preferences. 
- 
• 
Think: trained exclusively on reasoning-intensive tasks from both our post-training datasets.

