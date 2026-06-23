## **2.2 LLM Memorization**
The billion-parameter scale enhances LLM capabilities but also magnifies the privacy concerns. Carlini et al. (2021a, 2023) demonstrate that LLMs can memorize parts of their training data. There is a risk that LLMs may generate the training data when prompted appropriately. These are known as _exact memorization_ which can be utilized by the adversaries to extract the exact training data. Nasr et al. (2025) demonstrated that the LLM safety alignment fails to mitigate the privacy risks.

## **1 Introduction**
Large language models (LLMs) have become the foundation of modern natural language processing with a wide range of applications in various domains (Chang et al., 2024). The rapidly increasing deployment of LLMs raises serious concerns about data privacy (Yao et al., 2024). LLMs have been shown to memorize the training data which can be later extracted by adversaries (Carlini et al., 2023). Membership inference attacks 

> *Corresponding author: ruixuan.liu2@emory.edu

## **2.3 Defenses Against MIAs**
Other defenses which leverage adversarial training (Nasr et al., 2018) or ensemble architecture of models (Tang et al., 2022) are infeasible for LLMs due to the expensive computing cost. 

Generally, in the context of LLMs, there are still limited number of works on defense mechanisms against MIAs and memorization. There are two main approaches: sanitizing training data and differential privacy (DP). Pilán et al. (2022) propose a practical method to protect Personally Identifi- 

22873

## **Abstract**
Large language models (LLMs) have become the backbone of modern natural language processing but pose privacy concerns about leaking sensitive training data. Membership inference attacks (MIAs), which aim to infer whether a sample is included in a model’s training dataset, can serve as a foundation for broader privacy threats. Existing defenses designed for traditional classification models do not account for the sequential nature of text data.

## **2.2 LLM Memorization**
It is feasible to undo the safety alignment via finetuning and the adversaries can prompt the LLM to generate its training data.

## **Abstract**
As a result, they either require significant computational resources or fail to effectively mitigate privacy risks in LLMs. In this work, we propose DuoLearn, a lightweight yet effective empirical privacy defense for protecting training data of language models by leveraging token-specific characteristics. By analyzing token dynamics during training, we propose a token selection strategy that categorizes tokens into hard tokens for learning and memorized tokens for unlearning.

## 3.2 Selective Translation
This can lead to corrupted data that loses its functional integrity, rendering it less effective or even counterproductive for training LLMs on tasks requiring precise understanding of such structured or technical content.

## **Abstract**
Subsequently, our training-phase defense optimizes a novel dual-purpose tokenlevel loss to achieve a Pareto-optimal balance between utility and privacy. Extensive experiments demonstrate that our approach not only provides strong protection against MIAs but also improves language modeling performance by around 10% across various LLM architectures and datasets compared to the baselines.[1]

## **References**
- Sang Michael Xie, Hieu Pham, Xuanyi Dong, Nan Du, Hanxiao Liu, Yifeng Lu, Percy Liang, Quoc V Le, Tengyu Ma, and Adams Wei Yu. 2023. Doremi: Optimizing data mixtures speeds up language model pretraining. In _Thirty-seventh Conference on Neural Information Processing Systems_ . 

- Yifan Yao, Jinhao Duan, Kaidi Xu, Yuanfang Cai, Zhibo Sun, and Yue Zhang. 2024. A survey on large language model (llm) security and privacy: The good, the bad, and the ugly. _High-Confidence Computing_ , 4(2):100211.

## 5.1 Data Curation
To enhance the safety of pre-training data, documents containing unsafe content must be filtered out. Like quality filters, safety filters are composed of manually designed heuristic rules and machine learned filters, targeting, for instance, personally identifiable information (PII), toxicity or unwanted words or domains (Young et al., 2024; Cai et al., 2024; Bai et al., 2023b; Touvron et al., 2023d; Team et al., 2024).

## 10.3 Ensuring Safety, Fairness, and Interpretability
Ensuring safety, fairness, and interpretability in MLLMs is paramount, especially as these powerful models become increasingly integrated into diverse real-world applications. Their widespread deployment necessitates a rigorous focus on responsible AI principles to mitigate potential risks and ensure ethical and equitable outcomes. Safety, in the context of MLLMs, encompasses safeguarding against adversarial attacks, malicious inputs, and the generation of unsafe or harmful content.

## **4 Proposed Methodology – DuoLearn**
**Overview** . We assume the model trainer is the defender and the goal is to mitigate the privacy risk of the training data in the trained model. We further assume the trainer can get access to an auxiliary dataset for better calibrating the MIA signals, which can be a disjoint subset drawn from the same distribution of the training data. The general training process is illustrated in Figure 2.

## **5.1 Experiment Settings**
6.395<br>**0.507**<br>**0.482**<br>**0.518**<br>**0.500**|



Table 1: Overall Evaluation: Perplexity (PPL) and AUC scores of the MIAs with different signals (Loss/Ref/Mink/Zlib). For all metrics, the lower the value, the better the result. _Base_ in the method column indicates the pretrained LLMs without fine-tuning, thus it indicates lower bound for both utility and privacy risk.

## 5.1 Data Curation
Research has demonstrated that a high-quality, de-duplicated pre-training dataset is essential for the enhanced performance of pre-trained LLMs (Young et al., 2024; Lee et al., 2022). Given that a substantial portion of pre-training data is sourced from the web, ensuring the quality and safety of this data is crucial.

## **1 Introduction**
We observe that during training, some certain tokens carry stronger MIA signals than others, making the sample vulnerable to MIAs. Thus, we leverage the token sequence nature of LLMs and propose a dynamic token selection strategy during training to proactively identify and categorize tokens into hard tokens (those the model struggles with) and memorized tokens (those 

22872

## **4 Proposed Methodology – DuoLearn**
**Token Selection** . As our previous analysis, tokens contribute differently in membership inference risks. Thus, considering all tokens equally is not optimal for privacy defense with respect to the utility and privacy trade-off. DuoLearn defines two sets of tokens: hard tokens ( _Th_ ) and memorized tokens ( _Tm_ ). Hard tokens are the tokens that the current training models ( _θ_ ) have difficulty predicting, while memorized tokens are the tokens that the model has already memorized.

## **1 Introduction**
- We empirically demonstrate the effectiveness of the proposed defense mechanism across various LLM architectures and datasets. Our results show that our defense mechanism can provide robust privacy protection against MIAs with minimal degradation on language modeling performance.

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

## 1 Introduction
Verifying the quality of training data is a complex but essential component of developing effective LLMs. Typically, this involves curating a dataset, training a model, and evaluating the results against established benchmarks. While there has been substantial progress in data quality assessment, most of it has focused on English datasets [Gao et al.,, 2020; Raffel et al.,, 2020; Penedo et al.,, 2023], with Chinese emerging as a secondary focus [Longpre et al.,, 2024].

## **1 Introduction**
> 1The implementation code for DuoLearn is available at https://github.com/Emory-AIMS/duolearn 

(MIAs) (Shokri et al., 2017; Li et al., 2024a) aim to infer whether a sample is included in a model’s training data, serving as the foundation of broader privacy threats (Carlini et al., 2021b).

