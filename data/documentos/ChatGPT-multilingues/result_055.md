## 3.2 GigaVerbo-v2: Construction
Learned filters: The use of learned filters, particularly LLM-as-a-Judge approaches (gunasekar2023textbooksneed; penedo2024finewebdatasetsdecantingweb), has become increasingly popular for refining dataset quality beyond heuristic methods. 
- 
•

## 3.2.4 Quality Annotation via LLM Judges
Recent work has demonstrated that learned quality filters, particularly those based on LLM judgments, can provide more nuanced quality control than heuristic methods alone (gunasekar2023textbooksneed; penedo2024finewebdatasetsdecantingweb). Following this approach, we augment our heuristic filtering pipeline with two complementary dimensions of learned filtering: educational quality and toxicity.

## 5.1 Data Curation
The process of developing such dataset for a well-performing LLM can be organized into five parts: language identification, quality filtering, safety filtering, deduplication, and up-sampling of certain domains.

Language identification is crucial for subsequent filtering methods since heuristic rule filters are typically based on the statistical information of the dataset, which can vary significantly across different languages.

## 4.1.1 Multilingual Data from the Web
FineWeb is primarily English with a small amount of multilingual data. It has undergone more meticulous cleaning, including common URL-based filtering and custom filters for removing list-like documents, documents with repeated lines, and documents with potentially incorrect line formats. After thorough processing, FineWeb’s data quality surpasses other high-quality datasets such as SlimPajama and C4.

## 3.2 GigaVerbo-v2: Construction
- 
• 
Language-specific filtering: Works such as ClassiCC-PT and FineWeb 2 demonstrate that language-specific filtering pipelines outperform multilingual, English-centric approaches (almeida2025buildinghighqualitydatasetsportuguese; penedo2025fineweb2pipelinescale). 
- 
•

## 3.2.2 Data Filtering and Formatting
Quality filtering (FineWebQualityFilter and GopherQualityFilter): These filters enforce constraints on document structure and content quality to ensure documents have adequate punctuation and natural text flow. They also evaluate lexical properties, such as average word length and the presence of Portuguese stop words (e.g., como, que, para, por, com).

## 5.1 Data Curation
Learned filters typically involve task-specific trained models.
Examples include using KenLM252525https://github.com/kpu/kenlm to measure document perplexity or trained quality models to score data quality.
For instance, Cai et al. (2024) organize human annotators to label document quality and fine-tune BERT models to serve as filters.
LLaMA 3 (AI@Meta, 2024) finds that using LLaMA 2 to identify high-quality data yield excellent results, and leverages it to generate high-quality text data.

## 2.3 Data Curation Methods
A common trend leveraged by these large-scale corpora is the usage of rule-based filters that draw insights from both document structure and metadata, including attributes such as source URLs. This approach has garnered popularity due to its efficiency, a critical factor when dealing with such substantial text corpora [Rae et al.,, 2021; Suarez et al.,, 2020]. However, limited research exists to study the exact effects of these filters on the resulting LM [Penedo et al.,, 2023].

## 3.3 Quality Filtering
To address this, we implement a FAITH-based filtering mechanism utilizing LLMs. FAITH considers five crucial aspects for comparing original and translated samples: Fluency, Accuracy, Idiomaticity, Terminology, and Handling of Format. This approach leverages the generative and evaluative capabilities of a separate LLM to assess the quality of the translated outputs against the original source sentences. The LLM acts as an automated evaluator, scoring translations across these critical dimensions.

## 2.3 Data Curation Methods
Within the domain of machine learning-based selection methods, the work developed by Brown et al., [2020], which employs a logistic regression classifier for training data curation, stands out as a notable example. Building upon this, research has evolved to explore the use of the LM itself to filter harmful content, adhering to human-provided guidelines [Bai et al.,, 2022].

## 1 Introduction
The success of large language models (LLMs) largely depends on the data they are trained on. These models are built on massive collections of text, primarily sourced from the web, and their capabilities are shaped by the quality and quantity of this data [Liu et al.,, 2024; Dubey et al.,, 2024; Penedo et al., 2024a, ]. As LLMs scale in size and complexity, selecting and curating training data has emerged as a central challenge [Penedo et al., 2024a, ; Penedo et al.,, 2023; Kreutzer et al.,, 2022].

## **A.1 Training Data Selection**
Training data selection are methods that filter highquality data from noisy big data _before training_ to improve the model utility and training efficiency. There are several works leveraging reference models (Coleman et al., 2020; Xie et al., 2023), prompting LLMs (Li et al., 2024c), deduplication (Lee et al., 2022; Kandpal et al., 2022), and distribution matching (Kang et al., 2024). However, we do not aim to cover this data selection approach, as it is orthogonal and can be combined with ours.

## 1 Introduction
Large Language Models (LLMs) have achieved remarkable success across various natural language processing tasks, largely driven by vast amounts of high-quality English data Anil et al. (2023); Achiam et al. (2023); Bercovich et al. (2025). However, a significant performance disparity persists when these models are applied to non-English languages, especially those designated as low-resource Joshi et al. (2020); Jadhav et al. (2024).

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
O LLM [Large Language Model ou, traduzindo, grande modelo de linguagem] português Amália **tem estado em constante evolução pelo consórcio de universidades portuguesas que lidera o seu desenvolvimento.**

## 10.3 Ensuring Safety, Fairness, and Interpretability
This requires moving beyond simply generating text to providing insights into how the model arrived at a particular conclusion or prediction. For example, methods like probing tasks and attention visualization can help reveal the underlying linguistic knowledge and reasoning processes employed by MLLMs.

## 5.1 Data Curation
Turning to text deduplication, it significantly impacts LLM performance. Current deduplication methods include exact-match deduplication and fuzzy-match deduplication, using algorithms like MinHash and LSH (Young et al., 2024; Bi et al., 2024; Bai et al., 2023b; Team, 2023; AI@Meta, 2024). Effective deduplication ensures that redundant data does not skew the training process.

## 3.2 Selective Translation
Selective translation using LLMs is a technique where a Large Language Model is specifically instructed to translate only the linguistically adaptable portions of a given text, while meticulously preserving certain non-translatable elements.

## **C.2 The representation of societal values through language**
The digital text used as a basis in our analysis likely overrepresents younger, more educated, and privileged perspectives. To which extent such content biases vary across the languages included in this analysis is out of the scope of this paper. As a result, some of the LLM bias identified in this analysis may stem from ideological biases in the underlying text in a given language itself, rather than the quantity of available digital text in that language.

## 1 Overview
Large language models (LLMs) have radically transformed NLP, but the fruits of this progress have been unevenly distributed across languages (cohere2024gap). High-resource languages such as English have vast amounts of data and state-of-the-art models, whereas many low-resource languages lag far behind (hedderich-etal-2021-survey; ranathunga2021neuralmachinetranslationlowresource; joshi-etal-2020-state).

## Abstract
Using a continual pretraining setup, we study how different data selection and preprocessing strategies affect LLM performance when transitioning a model originally trained in English to another language. Our findings demonstrate the value of language-specific filtering pipelines, including classifiers for education, science, technology, engineering, and mathematics (STEM), as well as toxic content.

