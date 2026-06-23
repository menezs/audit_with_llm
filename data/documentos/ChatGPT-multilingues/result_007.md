## 2.2 Pretraining Corpus
However, despite covering more than one thousand languages, there was a reduced effort in some filtering steps, such as the absence of educational scores for non-English documents.

## 7.6 Toward Continual Pretraining
This volume is difficult to reach for low-resource languages when computational resources are constrained.

## 10.1 Democratizing Language Technology
This involves exploring advanced techniques such as adapter-based transfer, meta-learning for cross-lingual adaptation, and developing robust interlingua representations that capture universal linguistic properties. Furthermore, addressing the scarcity of data in low-resource languages necessitates sophisticated data augmentation and generation methods.

## 1 Introduction
A common and seemingly straightforward approach to address this data scarcity is to translate existing high-resource (e.g., English) alignment datasets into the target low-resource language. Nevertheless, conventional machine translation techniques frequently fall short. They often struggle to accurately preserve crucial non-translatable elements such as code snippets, complex mathematical expressions, and structured formats like JSON, leading to corrupted or functionally incorrect data.

## **6.2 Limitations of Web Scraping in LLM Training**
This issue is likely exacerbated in low-resource languages, where the limited available content may not capture the full diversity of views and values within the speaking community.

## 1 Introduction
Multilingual initiatives such as mC4 [Xue,, 2020], BLOOM [Le Scao et al.,, 2023], MADLAD [Kudugunta et al.,, 2024], and CulturaX [Nguyen et al.,, 2024] have attempted to bridge this gap. However, their aim to support over a hundred languages simultaneously often results in limited per-language representation [Le Scao et al.,, 2023] and inconsistent data quality across languages [Kreutzer et al.,, 2022].

## 1 Introduction
In this work, we focus on Portuguese, a language that remains underexplored in LLM research. Despite being the fifth most spoken language worldwide, Portuguese still has a limited amount of large-scale pretraining corpus. To address this, we investigate methods for constructing high-quality Portuguese corpora through large-scale web crawls from Common Crawl, applying various preprocessing and filtering techniques.

## **Limitations and Ethical Considerations**
There are several significant limitations of the MASSIVE dataset and of our modeling. Starting with the dataset, the per-language data quantities are relatively small at 19.5k total records and 11.5k records for training. Second, there are some lowquality utterances, both in the seed data and in the translations. For the most part, these are surfaced through the judgment scores we provide for each record, but if a user does filtering based on these judgments, then the data size decreases even further.

## Abstract
Multilingual large language models (LLMs) often demonstrate a performance gap between English and non-English languages, particularly in low-resource settings. Aligning these models to low-resource languages is essential yet challenging due to limited high-quality data. While English alignment datasets are readily available, curating equivalent data in other languages is expensive and time-consuming.

## 1 Introduction
Bridging this gap is critical for equitable AI development and broader global applicability. The primary impediment to aligning LLMs with low-resource languages lies in the scarcity of high-quality, diverse, and representative training data Cahyawijaya et al. (2024). While comprehensive English alignment datasets are abundant, the creation of analogous resources in other languages is often expensive and time-consuming.

## **2. Related Work**
Producing benchmarks to evaluate language models in downstream tasks is a daunting endeavor. The more complex the task, the more difficult it is to produce quality data that can be used to train models in a fine-tuning approach and test their capabilities. While highly resourced languages, such as English, include quite elaborate benchmarks (Wang et al., 2018, 2019), few evaluation datasets are available for other, less-resourced languages.[

## European Portuguese Benchmarks.
While translation enables rapid expansion of benchmarks across languages, many linguistic phenomena do not transfer cleanly, potentially compromising evaluation validity. This limitation has motivated the creation of resources designed natively in Portuguese. ALBA addresses this challenge by covering multiple linguistic dimensions and being developed entirely in pt-PT from the outset.

## 10.1 Democratizing Language Technology
Democratizing language technology and effectively addressing linguistic diversity represent paramount challenges in MLLM research. Current models often exhibit a significant performance disparity, favoring high-resource languages like English due to data abundance. Bridging this gap requires innovative approaches to cross-lingual transfer learning, enabling efficient knowledge transfer from resource-rich to resource-scarce languages.

## Abstract
As Large Language Models (LLMs) expand across multilingual domains, evaluating their performance in under-represented languages becomes increasingly important. European Portuguese (pt-PT) is particularly affected, as existing training data and benchmarks are mainly in Brazilian Portuguese (pt-BR).

## **1. Introduction**
Developing benchmark datasets is hard, usually demanding labeling by experts, especially for complex semantic-level tasks.

## 1 Overview
In Portuguese, for example, although recent years have seen growing interest in language-specific modeling (silva2025evaluationaiethicstools; Cruz-Castaneda_Amadeus_2025), only a small number of models have been developed and released in a fully open manner. Most high-performing systems remain closed-source or provide limited transparency regarding data, training procedures, and evaluation (abonizio2025sabia3technicalreport; gaia-gemma-3-4b-2025; jurema_7b_2025).

## **2 Related Work**
Prior researchers have emphasized the need to explore the unique challenges of low-resource languages (Simpson et al., 2008; Strassel and Tracey, 2016; Cruz and Cheng, 2020; Lakew et al., 2020; Marivate et al., 2020; Magueresse et al., 2020; Goyal et al., 2021), while the growing number and 

> 1https://github.com/alexa/massive 

4277

## **1 Introduction and Description**
*Corresponding author, jgmf@amazon.com. All authors were associated with Amazon at the time of publication. 

for multilingualism span the software stack and a variety of operational considerations, but one difficulty in creating massively multilingual NLU models is the lack of labeled data for training and evaluation, particularly data that is realistic for the task and that is natural for each given language. High naturalness typically requires human-based vetting, which is often costly.

## 3.2 GigaVerbo-v2: Construction
- 
• 
Language-specific filtering: Works such as ClassiCC-PT and FineWeb 2 demonstrate that language-specific filtering pipelines outperform multilingual, English-centric approaches (almeida2025buildinghighqualitydatasetsportuguese; penedo2025fineweb2pipelinescale). 
- 
•

## **6.2 Limitations of Web Scraping in LLM Training**
This recommendation aligns with our findings and underscores the need for a more thoughtful and deliberate approach to data collection and curation, especially for low-resource languages. Rather than relying solely on web scraping to amass large quantities of data, researchers and developers should focus on creating high-quality, well-documented datasets that accurately represent the linguistic and cultural nuances of diverse communities.

