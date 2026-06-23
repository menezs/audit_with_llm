## 1 Introduction
While Large Language Models (LLMs) have generally progressed remarkably, their progress in lower-resource languages has been less marked Zhang et al. (2023); Kim et al. (2024). High-resource languages form the prime focus, frequently relegating low-resource languages benchmarks to machine translation (MT) datasets.

## 5.1 Baseline Language Models
We evaluate multilingual instruction-tuned LLMs with 7B–12B parameters, including fully open-source and open-weight models from major families (e.g., OLMo, Mistral, Gemma, Qwen, and LLaMA). Models were selected based on strong reported Portuguese and multilingual performance, public availability, and architectural diversity, while controlling for model scale to enable fair comparison.

## 2 Related Work
Multilingual LLMs (MLLMs) offer a promising avenue for addressing LRL challenges, with their inherent capacity for zero-shot or few-shot cross-lingual transfer, including in-context learning abilities for LRLs Cahyawijaya et al. (2024). However, this multilinguality does not guarantee uniform performance across all languages; empirical studies reveal significant disparities, with high-resource languages often outperforming LRLs Hasan et al. (2024).

## 2.2 Multilingual Models with Portuguese Coverage
The multilingual frontier in 2025 is characterized by significant scale increases and architectural innovations that bring open-weight models (supporting Portuguese) closer to state-of-the-art performance across languages.

## Abstract
As Large Language Models (LLMs) expand across multilingual domains, evaluating their performance in under-represented languages becomes increasingly important. European Portuguese (pt-PT) is particularly affected, as existing training data and benchmarks are mainly in Brazilian Portuguese (pt-BR).

## 1 Introduction
In this work, we focus on Portuguese, a language that remains underexplored in LLM research. Despite being the fifth most spoken language worldwide, Portuguese still has a limited amount of large-scale pretraining corpus. To address this, we investigate methods for constructing high-quality Portuguese corpora through large-scale web crawls from Common Crawl, applying various preprocessing and filtering techniques.

## 9.3 MLLMs for Mathematics
Multilingual large language models perform exceptionally well in tasks such as text completion and machine translation. However, they exhibit notable limitations in solving, explaining, answering and recommending solutions for mathematical problems.

In this subsection, we will discuss recent advancements of MLLMs in the domain of mathematics.

## 2.1 Language Specialization
While most LLM development has focused on English, due to its abundant resources and research attention, several studies have shown that specializing models in a target language can yield substantial performance gains, particularly on benchmarks in that language [Gogoulou et al.,, 2024; Almeida et al.,, 2024; Abonizio et al.,, 2024; Pipatanakul et al.,, 2023; Bai et al.,, 2023; Martins et al.,, 2024; Nguyen et al.,, 2023].

## **ABSTRACT**
Weaker performance in low-resource languages, especially prominent in the Global South, may worsen digital divides. We discuss strategies proposed to address this, including developing multilingual LLMs from the ground up and enhancing fine-tuning on diverse linguistic datasets, as seen in African language initiatives. 

_**K**_ **eywords** Low-resource languages _·_ Large-language models _·_ Value representation

## 7.6 Toward Continual Pretraining
To bridge this capability gap, continual pretraining—adapting larger multilingual base models to Portuguese using our curated datasets—represents a promising direction for future work. This approach has been extensively explored in the Portuguese NLP literature (Pires_2023; almeida2024sabia2newgenerationportuguese; almeida2025buildinghighqualitydatasetsportuguese), though with varying degrees of success.

## 6 Multilingual Tuning
There are over 7,000 languages spoken on the planet, yet most existing LLMs are primarily English-based or have limited multilingual capabilities. This hampers access to cutting-edge Artificial Intelligence for non-English speakers and poses the risk of cultural uniformisation and the loss of linguistic diversity. To democratize LLMs across languages, a number of efforts have sought to extend tuning of MLLMs to multilingual scenarios.

## 1 Overview
However, the open-weight multilingual landscape has evolved dramatically, and achieving performance on par with current state-of-the-art multilingual LLMs—such as Qwen3 (yang2025qwen3)—has become increasingly challenging, prompting us to rethink and redesign our approaches to developing language models tailored to specific linguistic domains.

## References
Llms in the loop: Leveraging large language model annotations for active learning in low-resource languages.
In *Joint European Conference on Machine Learning and Knowledge Discovery in Databases*, pages 397–412.
- 
Lai et al. (2024)
Wen Lai, Mohsen Mesgar, and Alexander Fraser. 2024.
Llms beyond english: Scaling the multilingual capability of llms with cross-lingual feedback.
In *Findings of the Association for Computational Linguistics ACL 2024*, pages 8186–8213.
- 
Lee et al. (2025)

## **2.1.2 GPT-4-turbo**
The report states, "GPT-4 outperforms the English-language performance of GPT-3.5 and existing language models (Chinchilla and PaLM) for the majority of languages we tested, including low-resource languages such as Latvian, Welsh, and Swahili." In these tests, English achieved an 85.5% accuracy score on the MMLU, while Swahili reached 78.5%, German 83.7%, Latvian 80.9%, and Welsh 77.5% (OpenAI, 2023, p. 8).

## Abstract
Multilingual large language models (LLMs) often demonstrate a performance gap between English and non-English languages, particularly in low-resource settings. Aligning these models to low-resource languages is essential yet challenging due to limited high-quality data. While English alignment datasets are readily available, curating equivalent data in other languages is expensive and time-consuming.

## Abstract
This paper provides a comprehensive survey of the latest research on multilingual large language models (MLLMs). MLLMs not only are able to understand and generate language across linguistic boundaries, but also represent an important advancement in artificial intelligence.

We first discuss the architecture and pre-training objectives of MLLMs, highlighting the key components and methodologies that contribute to their multilingual capabilities.

## 1 Introduction
This leaves a considerable gap in our understanding of how to develop and optimize LLMs for other languages [Almeida et al.,, 2025; Moayeri et al.,, 2024].

## 3.1 Dense Transformer
MLLMs tend typically to adopt the same architecture as monolingual LLMs, even in the era of pre-trained language models (Bendale et al., 2024). However, the finer details of the Transformer architecture can vary significantly when building a top performing language model, which inherently affects the performance and stability of pre-training.

## 1 Overview
Large language models (LLMs) have radically transformed NLP, but the fruits of this progress have been unevenly distributed across languages (cohere2024gap). High-resource languages such as English have vast amounts of data and state-of-the-art models, whereas many low-resource languages lag far behind (hedderich-etal-2021-survey; ranathunga2021neuralmachinetranslationlowresource; joshi-etal-2020-state).

## Translation Evaluation
Numerous studies have demonstrated that LLMs possess the ability to perform multilingual translation tasks. Research has specifically investigated the multilingual translation capabilities of models like BLOOM (Bawden & Yvon, 2023) and diverse kinds of LLMs (Zhu et al., 2023a).

