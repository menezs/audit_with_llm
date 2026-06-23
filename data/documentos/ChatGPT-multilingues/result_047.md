## **1 Introduction**
Large language models (LLMs) have become the foundation of modern natural language processing with a wide range of applications in various domains (Chang et al., 2024). The rapidly increasing deployment of LLMs raises serious concerns about data privacy (Yao et al., 2024). LLMs have been shown to memorize the training data which can be later extracted by adversaries (Carlini et al., 2023). Membership inference attacks 

> *Corresponding author: ruixuan.liu2@emory.edu

## **2.3 Defenses Against MIAs**
Other defenses which leverage adversarial training (Nasr et al., 2018) or ensemble architecture of models (Tang et al., 2022) are infeasible for LLMs due to the expensive computing cost. 

Generally, in the context of LLMs, there are still limited number of works on defense mechanisms against MIAs and memorization. There are two main approaches: sanitizing training data and differential privacy (DP). Pilán et al. (2022) propose a practical method to protect Personally Identifi- 

22873

## **1 Introduction**
In this paper, we propose a defense mechanism for membership inference attacks on LLMs – DuoLearn. A recent study (Lin et al., 2024) reveals that using a carefully selected subset of tokens during training can match or even surpass the performance of using all tokens in language modeling. In the meantime, MIAs mainly exploit loss-based signals associated with a sample (Mattern et al., 2023; Carlini et al., 2021a).

## **Abstract**
Large language models (LLMs) have become the backbone of modern natural language processing but pose privacy concerns about leaking sensitive training data. Membership inference attacks (MIAs), which aim to infer whether a sample is included in a model’s training dataset, can serve as a foundation for broader privacy threats. Existing defenses designed for traditional classification models do not account for the sequential nature of text data.

## **3 How Do Tokens Contribute to Membership Inference Risks?**
Overall, the analysis suggests that the sample-level membership inference risk in language modeling stem from the cumulative effect of many tokens. This poses challenges for defense methods, as they need tokenlevel granularity to isolate and mitigate specific sources of leakage. Additionally, it is non-trivial to develop a defense method that widely affects a large number of tokens without disrupting the complex token dependencies essential for model utility.

## 1 Introduction
The path forward for MLLMs is not without challenges. While many surveys have explored specific aspects of MLLMs (Xu et al., 2024e; Qin et al., 2024), such as their training data, architecture or applications, a comprehensive examination of their multilingual capabilities, limitations, and challenges is lacking.

Additionally, critical issues related to responsible AI, such as fairness and toxicity, have not been adequately addressed in that context (Philippy et al., 2023; Tang et al., 2024).

## **Abstract**
As a result, they either require significant computational resources or fail to effectively mitigate privacy risks in LLMs. In this work, we propose DuoLearn, a lightweight yet effective empirical privacy defense for protecting training data of language models by leveraging token-specific characteristics. By analyzing token dynamics during training, we propose a token selection strategy that categorizes tokens into hard tokens for learning and memorized tokens for unlearning.

## **2.2 LLM Memorization**
The billion-parameter scale enhances LLM capabilities but also magnifies the privacy concerns. Carlini et al. (2021a, 2023) demonstrate that LLMs can memorize parts of their training data. There is a risk that LLMs may generate the training data when prompted appropriately. These are known as _exact memorization_ which can be utilized by the adversaries to extract the exact training data. Nasr et al. (2025) demonstrated that the LLM safety alignment fails to mitigate the privacy risks.

## **1 Introduction**
Even though the classic differentially private (DP) training algorithm (Abadi et al., 2016) provides a strong defense, this approach comes at the inevitable cost of increased computation and reduced utility (Li et al., 2022a; Bu et al., 2023b), which may not be desirable when the model trainer serves as the defender.

## **References**
- Haoran Li, Yulin Chen, Jinglong Luo, Jiecong Wang, Hao Peng, Yan Kang, Xiaojin Zhang, Qi Hu, Chunkit Chan, Zenglin Xu, Bryan Hooi, and Yangqiu Song. 2024a. Privacy in large language models: Attacks, defenses and future directions. _Preprint_ , arXiv:2310.10383.

## **1 Introduction**
For example, the series of Min-K works (Zhang et al., 2025; Shi et al., 2024) uses the token-level loss on outlier tokens and significantly enhance MIAs for LLMs. Thus, conventional data sanitization or regularization techniques have limited defense effectiveness (Kandpal et al., 2022; Liu et al., 2024b).

## References
- Carlini et al., [2021] Carlini, N., Tramer, F., Wallace, E., Jagielski, M., Herbert-Voss, A., Lee, K., Roberts, A., Brown, T., Song, D., and Erlingsson, U. (2021). Extracting Training Data from Large Language Models. In 30th USENIX Security Symposium (USENIX Security 21), pages 2633–2650.

## **References**
- Michael Duan, Anshuman Suri, Niloofar Mireshghallah, Sewon Min, Weijia Shi, Luke Zettlemoyer, Yulia Tsvetkov, Yejin Choi, David Evans, and Hannaneh Hajishirzi. 2024. Do membership inference attacks work on large language models? In _Conference on Language Modeling (COLM)_ . 

- Qizhang Feng, Siva Rajesh Kasa, Santhosh Kumar Kasa, Hyokun Yun, Choon Hui Teo, and Sravan Babu Bodapati. 2025. Exposing privacy gaps: Membership inference attack on preference data for llm alignment. _Preprint_ , arXiv:2407.06443.

## **References**
- Martin Abadi, Andy Chu, Ian Goodfellow, H Brendan McMahan, Ilya Mironov, Kunal Talwar, and Li Zhang. 2016. Deep learning with differential privacy. In _Proceedings of the 2016 ACM SIGSAC conference on computer and communications security_ , pages 308–318. 

- Guy Amit, Abigail Goldsteen, and Ariel Farkash. 2024. Sok: Reducing the vulnerability of fine-tuned language models to membership inference attacks. _Preprint_ , arXiv:2403.08481.

## 2.1 Language Specialization
While most LLM development has focused on English, due to its abundant resources and research attention, several studies have shown that specializing models in a target language can yield substantial performance gains, particularly on benchmarks in that language [Gogoulou et al.,, 2024; Almeida et al.,, 2024; Abonizio et al.,, 2024; Pipatanakul et al.,, 2023; Bai et al.,, 2023; Martins et al.,, 2024; Nguyen et al.,, 2023].

## 1 Introduction
The success of large language models (LLMs) largely depends on the data they are trained on. These models are built on massive collections of text, primarily sourced from the web, and their capabilities are shaped by the quality and quantity of this data [Liu et al.,, 2024; Dubey et al.,, 2024; Penedo et al., 2024a, ]. As LLMs scale in size and complexity, selecting and curating training data has emerged as a central challenge [Penedo et al., 2024a, ; Penedo et al.,, 2023; Kreutzer et al.,, 2022].

## References
Qing Chen.
RTP-LX: can llms evaluate toxicity in multilingual scenarios?
*CoRR*, abs/2404.14397, 2024. doi: 10.48550/ARXIV.2404.14397. URL https://doi.org/10.48550/arXiv.2404.14397.
- 
DeepSeek-AI et al. (2024a)

## 10.3 Ensuring Safety, Fairness, and Interpretability
This requires developing robust defense mechanisms, including techniques like adversarial training and input sanitization, to enhance MLLM resilience against malicious exploitation. Furthermore, establishing clear safety guidelines and protocols for MLLM deployment is crucial, outlining best practices for data handling, model training, and user interaction.

## **References**
- Nicholas Carlini, Florian Tramer, Eric Wallace, Matthew Jagielski, Ariel Herbert-Voss, Katherine Lee, Adam Roberts, Tom Brown, Dawn Song, Ulfar Erlingsson, et al. 2021b. Extracting training data from large language models. In _30th USENIX Security Symposium (USENIX Security 21)_ , pages 2633– 2650.

## 3.1.4 Filtering: Neural Network-Based Selection
for training a language model in Portuguese’., our classifiers focus on more specific objectives, such as measuring the presence of STEM-related content. We opted for these more niche objectives (STEM, educational, and toxic content) based on our preliminary tests, which indicated that broader objectives, such as evaluating overall quality of a document, can lead to inconsistencies in LLM annotation, given that the concept of “text quality” is inherently ambiguous without further specification.

