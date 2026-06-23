## 3.2.4 Quality Annotation via LLM Judges
Recent work has demonstrated that learned quality filters, particularly those based on LLM judgments, can provide more nuanced quality control than heuristic methods alone (gunasekar2023textbooksneed; penedo2024finewebdatasetsdecantingweb). Following this approach, we augment our heuristic filtering pipeline with two complementary dimensions of learned filtering: educational quality and toxicity.

## **6.1 Proposed Solutions**
1. Democratizing AI Development: Open-source initiatives in AI offer promising avenues for more inclusive language representation. Collaborative efforts among diverse linguistic communities can lead to the development of models that better reflect global linguistic diversity. The Masakhane research community demonstrates how grassroots African NLP research can contribute to closing the digital divide (Litre et al., 2022).

## **6.1 Proposed Solutions**
3. Collaborative Data Sharing and Local Digital Spaces: Partnerships between AI developers and local digital initiatives can unlock valuable linguistic data currently siloed in community-specific platforms. This approach not only enriches training datasets but also empowers local communities in shaping AI development. The development of AFRIMTE, a human evaluation dataset for 13 typologically diverse African languages, exemplifies this approach (Adelani et al., 2023).

## 2.2 Pretraining Corpus
Data quality is a driving factor in the quality of machine learning models in general. Large language models are no different: they are typically trained on massive corpora that include documents of varying quality, which are naturally hard to clean and handle.

## **Acknowledgements**
This research was partially supported by: PORTULAN CLARIN – Research Infrastructure for the Science and Technology of Language, funded by Lisboa 2020, Alentejo 2020 and FCT (PINFRA/22117/2016); ACCELERAT.AI – Multilingual Intelligent Contact Centers, funded by IAPMEI (C625734525-00462629); ALBERTINA – Foundation Encoder Model for Portuguese and AI, funded by FCT (CPCA-IAC/AV/478394/2022); and Base Funding (UIDB/00027/2020) and Programmatic Funding (UIDP/00027/2020) of the Artificial Intelligence and

## 5.1 Data Curation
Learned filters typically involve task-specific trained models.
Examples include using KenLM252525https://github.com/kpu/kenlm to measure document perplexity or trained quality models to score data quality.
For instance, Cai et al. (2024) organize human annotators to label document quality and fine-tune BERT models to serve as filters.
LLaMA 3 (AI@Meta, 2024) finds that using LLaMA 2 to identify high-quality data yield excellent results, and leverages it to generate high-quality text data.

## 1 Introduction
We will discuss data construction strategies, model training and fine-tuning approaches, and core Responsible AI issues such as fairness, bias and toxicity in the context of MLLMs. We will also analyze the specific challenges MLLMs encounter in handling linguistic diversity, along with relevant evaluation methodologies. Furthermore, we will delve into the practical challenges of deploying MLLMs in real-world language communities and application domains.

## References
- Gemma 2: improving open language models at a practical size. CoRR abs/2408.00118. External Links: Link, Document, 2408.00118 Cited by: Table 3.
- Advancing generative AI for portuguese with open decoder gervásio PT. CoRR abs/2402.18766. External Links: Link, Document, 2402.18766 Cited by: Table 3.
- Large language models lack understanding of character composition of words. External Links: 2405.11357, Link Cited by: §3.2.4, §5.3, §5.3.

## 1 Overview
- 
• 
Large-scale Portuguese corpus. A 320B-token cleaned corpus with rich educational and toxicity annotations (GigaVerbo-v2), plus 9.3B synthetic tokens for domain coverage (GigaVerbo-v2 Synth). 
- 
• 
Annotation and filtering models. Educational, toxicity, and instruction-quality classifiers trained from new auxiliary datasets and released for community use. 
- 
•

## **B.4 Emerging African Initiatives and Challenges**
By doing so, we can work towards a future where AI truly reflects and serves the rich tapestry of human linguistic diversity, while also leveraging its potential to address global challenges in education, health, and information access. 

Our analysis of the existing research reveals several key insights and potential contradictions in the field of language representation in AI, particularly concerning low-resource languages:

## 3 Pretraining Data
In this work, we introduce GigaVerbo-v2, an updated and substantially improved version of the original corpus. The development of GigaVerbo-v2 was informed by recent advances in corpus construction methodology, particularly the emphasis on language-specific filtering, learned quality classifiers, and synthetic data augmentation. We first survey related efforts in Portuguese corpus construction to contextualize our approach, then detail the technical pipeline used to build GigaVerbo-v2.

## Abstract
Using a continual pretraining setup, we study how different data selection and preprocessing strategies affect LLM performance when transitioning a model originally trained in English to another language. Our findings demonstrate the value of language-specific filtering pipelines, including classifiers for education, science, technology, engineering, and mathematics (STEM), as well as toxic content.

## 3 Pretraining Data
At the time of its release, GigaVerbo was among the largest openly available Portuguese text corpora, alongside other notable efforts such as ClassiCC-PT (almeida2025buildinghighqualitydatasetsportuguese), Jabuticaba (Cruz-Castaneda_Amadeus_2025), and CrawlPT (garcia2024crawlptlargescalecleanedportugueseweb).

## **B.3 The "Spillover" Effect and Its Implications**
Litre et al. (2022) suggest that participatory Natural Language Processing (NLP) could be part of the solution, noting that "grassroots African NLP research communities such as Masakhane, can contribute to closing the digital divide." Such initiatives could help in detecting and addressing language biases while promoting inclusivity and cultural sensitivity in AI systems.

## **6.2 Limitations of Web Scraping in LLM Training**
These issues are particularly acute for languages and cultures with limited online presence, effectively amplifying existing digital divides. 

This realization necessitates a fundamental shift in how we approach data collection for AI training, especially for underrepresented languages and cultures. This realization necessitates a critical reevaluation of data collection methods for AI training. Future research should explore alternative approaches that can capture the linguistic and cultural richness 

18

## **B.3 The "Spillover" Effect and Its Implications**
Furthermore, the authors highlight the importance of interdisciplinary approaches in tackling these challenges, stating that "Interdisciplinarity is unavoidable to tackle language biases, and NLP researchers developing guidelines for bias identification and correction acknowledge this" (Litre et al., 2022). This underscores the need for collaboration between AI researchers, linguists, social scientists, and local communities to develop more culturally aware and nuanced language models.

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

## 11 Conclusion
In this work, we presented Tucano 2, a fully open suite of Portuguese large language models spanning 0.5B to 3.5B parameters, accompanied by the complete stack of artifacts required for reproducible development: large-scale pretraining corpora (GigaVerbo-v2, GigaVerbo-v2 Synth), annotation and filtering models, supervised fine-tuning and preference datasets (GigaVerbo-v2 SFT, GigaVerbo-v2 Preferences), a Portuguese evaluation suite, and all training recipes and code—released under permissive licenses.

## 2.2 Pretraining Corpus
Gigaverbo [Corrêa et al.,, 2024] is a recent large Portuguese corpus with more than 100M documents; it aggregates multiple Portuguese subsets from previously existing datasets and then further filters documents using a general-purpose quality classifier developed by Gigaverbo authors. The corpus was used in the train of the Tucano models, Portuguese LLMs up to 2.4B parameters trained from scratch.

