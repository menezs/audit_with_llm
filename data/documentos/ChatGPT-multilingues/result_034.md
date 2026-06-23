## **2.1.1 GPT-4o**
For instance, the tokenizer reduces the number of tokens required for Hindi by 2.9 times—from 90 to 31—and achieves similar efficiency gains across other languages, such as German (1.2x fewer tokens), English (1.1x fewer tokens), and Vietnamese (1.5x fewer tokens). These reductions not only streamline processing but also reduce the cost and time associated with non-English language tasks, which makes GPT-4o 50% cheaper to use via the API.

## 4 Tokenization
As previously noted in prior work (finardi2021berta; larcher2023cabrita; correa2024teenytinyllama), the efficiency of a tokenization scheme in compressing a given language directly affects the training cost of the corresponding language model. A tokenizer specifically tailored to a target domain can significantly reduce the number of tokens required to encode text (larcher2023cabrita; correa2024teenytinyllama), thereby reducing training time, inference latency, and computational costs.

## **2 Related Work**
With the rise of BERT and large pre-trained language models, we have also seen impressive demonstrations of zero-shot performance, where subword tokenization WordPiece overlap helps but is not even necessary to realize improvements (Pires et al., 2019; K et al., 2020), as well as production multilingual NLU improvements with distillation and full fine-tuning (FitzGerald et al., 2022).

## Multilingual Instruction Tuning
First, several studies suggest that simply performing monolingual instruction tuning on a single language can lead to certain degrees of zero-shot cross-lingual transfer (Muennighoff et al., 2023b; Shaham et al., 2024b; Chirkova & Nikoulina, 2024).

## 5.3 Results Analysis
This contrast in performance may be attributed to the way LLMs process natural language, specifically the segmentation of words into tokens. Although tokenization can enhance performance on tasks involving syntax and grammatical structures Choudhary et al. (2025); Waldis et al. (2024); Warstadt et al. (2023), it can adversely affect others, such as word insertion and retrieval, as well as character counting, insertion, and deletion Shin and Kaneko (2024).

## **A.1 Data Pollution in GPT-4o’s Chinese Training Data**
Although OpenAI claims that its latest LLM, GPT-4o, offers improved multilingual performance due to a new tokenization tool, the case for Mandarin reveals unique challenges. Zeyi Yang (2024) reports that GPT-4o’s Chinese token library is polluted by spam, pornography, and gambling-related content. Researchers found that both the longest and shortest tokens in the Chinese library reflected these inappropriate topics to a significant degree.

## 8.2 Interpretability of Cross-lingual Transfer
Cross-lingual transfer refers to the transfer of knowledge from one language to another. Despite the challenges posed by differences between languages, similar concepts can facilitate this process.

Studies have shown that zero-shot and few-shot cross-lingual transfer occurs in MLLMs (Xu et al., 2023c). While some attribute this phenomenon to shared sub-word tokens (Deshpande et al., 2022), others argue that parameter sharing (Conneau et al., 2020b) and network depth (K et al., 2020) are more crucial.

## 8.3 Interpretability of Linguistic Bias
This bias may stem from the distribution imbalance between high- and low-resource datasets, causing the model to shift inputs from various languages to high-resource languages, particularly English, to process information (Zhao et al., 2024c).

Additionally, it has been suggested that this bias could be due to the close proximity between the space of English tokens and abstract concepts, further contributing to linguistic bias in MLLMs (Wendler et al., 2024).

## 4 Tokenization
Building on our previous experience with Portuguese-only tokenizers, we extended our focus to include a multilingual mixture of Portuguese, English, and code. This decision was motivated by our training mixture, which incorporates high-quality English and code data alongside Portuguese content (see Section 7). An efficient tokenizer that handles all three domains enables us to leverage these resources without introducing data outside our tokenizer’s domain.

## Abstract
Abstract. The performance of large language models (LLMs) is deeply influenced by the quality and composition of their training data. While much of the existing work has centered on English, there remains a gap in understanding how to construct effective training corpora for other languages. We explore scalable methods for building web-based corpora for LLMs. We apply them to build a new 120B token corpus in Portuguese that achieves competitive results to an industrial-grade corpus.

## Abstract
Multilingual large language models (LLMs) often demonstrate a performance gap between English and non-English languages, particularly in low-resource settings. Aligning these models to low-resource languages is essential yet challenging due to limited high-quality data. While English alignment datasets are readily available, curating equivalent data in other languages is expensive and time-consuming.

## **A.2 Biased Nature of Public Available Training Data for Chinese**
The tokenization issue in GPT-4o raises broader concerns about China’s digital ecosystem, particularly regarding the availability of high-quality training data for Mandarin. While other LLMs may not exhibit the same tokenization problems as GPT-4o, the underlying issue points to a significant bias in the datasets used for training Chinese LLMs, which could significantly affect their ability to accurately represent societal values.

## 2 Related Work
Multilingual LLMs (MLLMs) offer a promising avenue for addressing LRL challenges, with their inherent capacity for zero-shot or few-shot cross-lingual transfer, including in-context learning abilities for LRLs Cahyawijaya et al. (2024). However, this multilinguality does not guarantee uniform performance across all languages; empirical studies reveal significant disparities, with high-resource languages often outperforming LRLs Hasan et al. (2024).

## 10.1 Democratizing Language Technology
Democratizing language technology and effectively addressing linguistic diversity represent paramount challenges in MLLM research. Current models often exhibit a significant performance disparity, favoring high-resource languages like English due to data abundance. Bridging this gap requires innovative approaches to cross-lingual transfer learning, enabling efficient knowledge transfer from resource-rich to resource-scarce languages.

## 1 Introduction
- 
•
We introduce ClassiCC-PT, a large web corpus in Portuguese with 120B tokens. We demonstrate that our dataset is competitive with other industry-grade corpora of the same size [Overwijk et al.,, 2022]. 
- 
•
We analyze how various data processing techniques and selection strategies influence the performance of large language models (LLMs) during continued pretraining. 
- 
•

## Abstract
As Large Language Models (LLMs) expand across multilingual domains, evaluating their performance in under-represented languages becomes increasingly important. European Portuguese (pt-PT) is particularly affected, as existing training data and benchmarks are mainly in Brazilian Portuguese (pt-BR).

## 9 Application
At present, MLLMs abound more for English and Chinese, and there are fewer suitable for low-resource languages, which greatly hinders the development of generative AI on a global scale. In this section, we address the development trajectory and recent progress of MLLMs across different domains, focusing on their practical applications, as shown in Figure 7.

## **2.1.1 GPT-4o**
GPT-4o, trained on data up until October 2023, has been documented to show significant advancements in handling non-English languages compared to previous models, according to OpenAI’s official documentation. While GPT-4o matches the performance of GPT-4 Turbo on English text and code, it notably exhibits marked improvements in processing non-English languages. These enhancements are largely due to the introduction of a new tokenizer that optimizes the model’s efficiency in handling non-English text.

## References
- PORTULAN ExtraGLUE datasets and models: kick-starting a benchmark for the neural processing of Portuguese. In Workshop on Building and Using Comparable Corpora (BUCC) @ LREC-COLING 2024, P. Zweigenbaum, R. Rapp, and S. Sharoff (Eds.), pp. 24–34. External Links: Link Cited by: §2.
- Broken words, broken performance: effect of tokenization on performance of llms. External Links: 2512.21933, Link Cited by: §3.2.4.

## 2.1 Language Specialization
While most LLM development has focused on English, due to its abundant resources and research attention, several studies have shown that specializing models in a target language can yield substantial performance gains, particularly on benchmarks in that language [Gogoulou et al.,, 2024; Almeida et al.,, 2024; Abonizio et al.,, 2024; Pipatanakul et al.,, 2023; Bai et al.,, 2023; Martins et al.,, 2024; Nguyen et al.,, 2023].

