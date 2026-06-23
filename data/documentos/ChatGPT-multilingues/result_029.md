## ClassiCC-PT.
The resulting corpus contains approximately 120 billion tokens and achieves performance comparable to industrial-grade corpora such as ClueWeb22, despite being constructed entirely from open infrastructure using publicly reproducible methods. ClassiCC-PT and its accompanying resources, including learned filters for Portuguese and the Curió model family, are openly released on Hugging Face.

## Abstract
Abstract. The performance of large language models (LLMs) is deeply influenced by the quality and composition of their training data. While much of the existing work has centered on English, there remains a gap in understanding how to construct effective training corpora for other languages. We explore scalable methods for building web-based corpora for LLMs. We apply them to build a new 120B token corpus in Portuguese that achieves competitive results to an industrial-grade corpus.

## 3.2 GigaVerbo-v2: Construction
- 
• 
Language-specific filtering: Works such as ClassiCC-PT and FineWeb 2 demonstrate that language-specific filtering pipelines outperform multilingual, English-centric approaches (almeida2025buildinghighqualitydatasetsportuguese; penedo2025fineweb2pipelinescale). 
- 
•

## 1 Introduction
- 
•
We introduce ClassiCC-PT, a large web corpus in Portuguese with 120B tokens. We demonstrate that our dataset is competitive with other industry-grade corpora of the same size [Overwijk et al.,, 2022]. 
- 
•
We analyze how various data processing techniques and selection strategies influence the performance of large language models (LLMs) during continued pretraining. 
- 
•

## 4.4 Training from Scratch x Continued Pretraining
Our model, trained from scratch on 120 billion Portuguese tokens, achieves an NPM of 11.7. Doubling the training size by performing an additional epoch on the ClassiCC-PT dataset yields an extra 3.2 NPM points, bringing the total to 14.9. This score is comparable to that achieved by Tucano 1.1B [Corrêa et al.,, 2024], which is expected, as both models were trained on a similar number of Portuguese tokens, although using different datasets.

## 4.4 Training from Scratch x Continued Pretraining
| Model | Starting | Tokens | Poeta | Training | 
|---|---|---|---|---|
| Weights | Trained | (NPM) | Dataset | |
| Curió 1.1B | TinyLlama 1T | 1T EN + 120B PT | 27.1 | ClassiCC-PT (1 epoch) | 
| Ours ( from scratch) | Scratch | 120B PT | 11.7 | ClassiCC-PT (1 epoch) | 
| Ours ( from scratch) | Scratch | 240B PT | 14.9 | ClassiCC-PT (2 epoch) | 
| Tucano 1.1B | Scratch | 250B PT | 14.9 | Gigaverbo (1.5 epochs) | 
| TinyLlama 1T | Scratch | 1T EN | 17.4 | SlimPajama - 1T tokens |

## Quality filtering.
Samples scoring below 3.5 were removed, followed by benchmark decontamination and language filtering. The resulting dataset comprises 4.1M examples (2.15B tokens); full statistics are in Table 4.

## 4.2.1 Rule-Based Selection
All models were trained following a consistent methodology, starting from the TinyLlama checkpoint, which had been pretrained on 1 trillion tokens. The initial dataset contained a total of 120 billion tokens, which was reduced to 93 billion unique tokens after applying the MassiveWeb filtering rules. Further applying the C4 rules reduced the dataset size to 78 billion unique tokens.

## 2.1 Language Specialization
Tucano Corrêa et al., [2024] introduces models with up to 2.4 billion parameters, leveraging Gigaverbo, a mixture of datasets refined using custom classifiers. This work presents Curió 1.1B, a model trained on 120 billion unique tokens. Curió operates at a scale comparable to Tucano but is initialized from TinyLlama 1T [Zhang et al.,, 2024] rather than being trained from scratch.

## 7.4 Training Recipe
Throughout all stages, we maintain a Portuguese-dominant mixture (63% overall) and supplement with high-quality English educational content (FineWeb-Edu (penedo2024finewebdatasetsdecantingweb), FineMath), synthetic data (Cosmopedia-v2 (allal2024cosmopedia), GigaVerbo-v2 Synth), and reasoning-focused datasets (OpenScience, Big Reasoning Traces, Math Meta Reasoning Filtered). The total training volume is approximately 408 billion tokens, distributed across 195,000 optimization steps.

## Curió.
The Curió family (almeida2025buildinghighqualitydatasetsportuguese) represents a continued pretraining approach that adapts English LLaMA models (TinyLLaMA-1T and LLaMA-2-7B) to Portuguese. Curió-1B and Curió-7B are trained on approximately 150 billion tokens drawn primarily from the ClassiCC-PT corpus, leveraging cross-lingual transfer to inherit structural knowledge from their English base models.

## 1 Overview
In this work, we introduce Tucano 2, a new generation of open Portuguese LLMs that substantially extends our earlier efforts. We construct a large-scale, high-quality Portuguese corpus of approximately 320 billion tokens, enriched with educational and toxicity annotations and complemented by 9.3 billion synthetic tokens to mitigate domain gaps. To support data curation, we develop auxiliary datasets and train specialized annotation models for educational content, toxicity, and instruction quality.

## 4.2.3 Neural Network-Based Selection
We conducted an experiment using a mixture of datasets to assess whether the educational and STEM-focused documents contributed valuable information to the model. The baseline dataset for this comparison was a subset of the ClueWeb dataset, containing a total of 80 billion tokens. We then created a mixed dataset by combining this ClueWeb subset with the educational and STEM documents from ClassiCC-PT, increasing the total token count to approximately 100 billion.

## ClassiCC-PT.
Developed by almeida2025buildinghighqualitydatasetsportuguese, ClassiCC-PT is built directly from raw Common Crawl snapshots using a principled and fully auditable pipeline inspired by the FineWeb series (penedo2024finewebdatasetsdecantingweb; penedo2025fineweb2pipelinescale).

## 1 Overview
- 
• 
Large-scale Portuguese corpus. A 320B-token cleaned corpus with rich educational and toxicity annotations (GigaVerbo-v2), plus 9.3B synthetic tokens for domain coverage (GigaVerbo-v2 Synth). 
- 
• 
Annotation and filtering models. Educational, toxicity, and instruction-quality classifiers trained from new auxiliary datasets and released for community use. 
- 
•

## 3.1.2 From HTML to Text
In the result section, we will discuss the impact of each processing step. Our final dataset comprises 125 billion Portuguese tokens, comparable to other major open-source Portuguese corpora, such as mC4 [Xue,, 2020] (160 billion tokens), ClueWeb22-A [Overwijk et al.,, 2022], which contains approximately 100 billion tokens, and Gigaverbo [Corrêa et al.,, 2024], which contains 130 billion unique tokens.

## 4.3 Comparison with Other Datasets
ClassiCC-PT and ClueWeb significantly outperform the mC4 dataset, demonstrating that well-curated preprocessing strategies can yield high-quality datasets even without the resources and scale of commercial-level pipelines. This finding underscores the potential for researchers to create competitive datasets using more accessible techniques, thereby democratizing advancements in Portuguese-language NLP.

## 3 Pretraining Data
A high-quality pretraining corpus is foundational to effective language model development. In our prior work with Tucano, we introduced GigaVerbo, a large-scale Portuguese text corpus comprising over 200 billion tokens across 145 million documents (correa2025tucanoadvancingneuraltext).

## 5.2 Signal Analysis
To quantify benchmark reliability, we evaluate SmolLM3-3b (bakouch2025smollm3), a 3-billion-parameter multilingual model trained on 11.5 trillion tokens—including Portuguese, albeit in a smaller and more diluted proportion—across multiple checkpoints from its training run. Following penedo2025fineweb2pipelinescale, we define three signal-quality metrics:

## 8.1 Motivation
However, the Qwen3 series employs a vocabulary of 151K tokens—approximately three times that of our Portuguese-optimized tokenizer (Section 4). This large, multilingual vocabulary introduces significant inefficiencies for Portuguese-focused tasks: many tokens are irrelevant to Portuguese, inflating memory consumption during training and reducing inference throughput.

