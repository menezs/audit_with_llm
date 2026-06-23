## **1 Introduction**
Large language models (LLMs) have become the foundation of modern natural language processing with a wide range of applications in various domains (Chang et al., 2024). The rapidly increasing deployment of LLMs raises serious concerns about data privacy (Yao et al., 2024). LLMs have been shown to memorize the training data which can be later extracted by adversaries (Carlini et al., 2023). Membership inference attacks 

> *Corresponding author: ruixuan.liu2@emory.edu

## **5.2 Overall Evaluation**
For example, on the Wikipedia dataset, DuoLearn delivers perplexity reduction by 15% to 27%. Moreover, Table 5 (Appendix D) provides the TPR at 1% FPR. Both DPSGD and DuoLearn successfully reduce the TPR to _∼_ 0.02 for all LLMs and datasets. _Overall, across multiple LLM architectures and datasets, DuoLearn consistently offers ideal privacy protection with little trade-off in language modeling performance._ 

**Privacy-Utility Trade-off.** To investigate the

## **Abstract**
Large language models (LLMs) have become the backbone of modern natural language processing but pose privacy concerns about leaking sensitive training data. Membership inference attacks (MIAs), which aim to infer whether a sample is included in a model’s training dataset, can serve as a foundation for broader privacy threats. Existing defenses designed for traditional classification models do not account for the sequential nature of text data.

## 3.1.4 Filtering: Neural Network-Based Selection
for training a language model in Portuguese’., our classifiers focus on more specific objectives, such as measuring the presence of STEM-related content. We opted for these more niche objectives (STEM, educational, and toxic content) based on our preliminary tests, which indicated that broader objectives, such as evaluating overall quality of a document, can lead to inconsistencies in LLM annotation, given that the concept of “text quality” is inherently ambiguous without further specification.

## **2.3 Defenses Against MIAs**
Other defenses which leverage adversarial training (Nasr et al., 2018) or ensemble architecture of models (Tang et al., 2022) are infeasible for LLMs due to the expensive computing cost. 

Generally, in the context of LLMs, there are still limited number of works on defense mechanisms against MIAs and memorization. There are two main approaches: sanitizing training data and differential privacy (DP). Pilán et al. (2022) propose a practical method to protect Personally Identifi- 

22873

## **Abstract**
Subsequently, our training-phase defense optimizes a novel dual-purpose tokenlevel loss to achieve a Pareto-optimal balance between utility and privacy. Extensive experiments demonstrate that our approach not only provides strong protection against MIAs but also improves language modeling performance by around 10% across various LLM architectures and datasets compared to the baselines.[1]

## **5.3 Ablation Study**
Figure 3: Privacy-utility trade-off of the methods while varying hyper-parameters. The Goldfish masking rate is set to 25%, 33%, and 50%. The privacy budget _ϵ_ of DPSGD is evaluated at 8, 16, 50, and 100. The weight _α_ of DuoLearn is varied at 0.0, 0.1, 0.2, 0.5, and 0.8. 

appropriate unlearning tokens without a reference model is challenging and conducting unlearning on an incorrect set hurts the language modeling performance. 

**==> picture [160 x 108] intentionally omitted <==**

## 5.1 Data Curation
To enhance the safety of pre-training data, documents containing unsafe content must be filtered out. Like quality filters, safety filters are composed of manually designed heuristic rules and machine learned filters, targeting, for instance, personally identifiable information (PII), toxicity or unwanted words or domains (Young et al., 2024; Cai et al., 2024; Bai et al., 2023b; Touvron et al., 2023d; Team et al., 2024).

## 2 Related Work
Large Language Models (LLMs) have demonstrated impressive capabilities, primarily due to extensive training on high-resource language data, leading to a performance disparity in low-resource languages (LRLs). To address this, various adaptation strategies have been explored, including continued pre-training on limited, authentic, or synthetically generated LRL corpora Joshi et al. (2024).

## **References**
- Martin Abadi, Andy Chu, Ian Goodfellow, H Brendan McMahan, Ilya Mironov, Kunal Talwar, and Li Zhang. 2016. Deep learning with differential privacy. In _Proceedings of the 2016 ACM SIGSAC conference on computer and communications security_ , pages 308–318. 

- Guy Amit, Abigail Goldsteen, and Ariel Farkash. 2024. Sok: Reducing the vulnerability of fine-tuned language models to membership inference attacks. _Preprint_ , arXiv:2403.08481.

## **6 Conclusion**
We introduced DuoLearn, an effective training framework defending against MIAs for LLMs. The extensive experiments demonstrate its robustness in protecting privacy while maintaining strong language modeling performance across various datasets and architectures. Although our study fo-

## **2.2 LLM Memorization**
The billion-parameter scale enhances LLM capabilities but also magnifies the privacy concerns. Carlini et al. (2021a, 2023) demonstrate that LLMs can memorize parts of their training data. There is a risk that LLMs may generate the training data when prompted appropriately. These are known as _exact memorization_ which can be utilized by the adversaries to extract the exact training data. Nasr et al. (2025) demonstrated that the LLM safety alignment fails to mitigate the privacy risks.

## Abstract
Abstract. The performance of large language models (LLMs) is deeply influenced by the quality and composition of their training data. While much of the existing work has centered on English, there remains a gap in understanding how to construct effective training corpora for other languages. We explore scalable methods for building web-based corpora for LLMs. We apply them to build a new 120B token corpus in Portuguese that achieves competitive results to an industrial-grade corpus.

## **References**
- Sang Michael Xie, Hieu Pham, Xuanyi Dong, Nan Du, Hanxiao Liu, Yifeng Lu, Percy Liang, Quoc V Le, Tengyu Ma, and Adams Wei Yu. 2023. Doremi: Optimizing data mixtures speeds up language model pretraining. In _Thirty-seventh Conference on Neural Information Processing Systems_ . 

- Yifan Yao, Jinhao Duan, Kaidi Xu, Yuanfang Cai, Zhibo Sun, and Yue Zhang. 2024. A survey on large language model (llm) security and privacy: The good, the bad, and the ugly. _High-Confidence Computing_ , 4(2):100211.

## Abstract
As Large Language Models (LLMs) expand across multilingual domains, evaluating their performance in under-represented languages becomes increasingly important. European Portuguese (pt-PT) is particularly affected, as existing training data and benchmarks are mainly in Brazilian Portuguese (pt-BR).

## **Abstract**
As a result, they either require significant computational resources or fail to effectively mitigate privacy risks in LLMs. In this work, we propose DuoLearn, a lightweight yet effective empirical privacy defense for protecting training data of language models by leveraging token-specific characteristics. By analyzing token dynamics during training, we propose a token selection strategy that categorizes tokens into hard tokens for learning and memorized tokens for unlearning.

## **5.2 Overall Evaluation**
Goldfish, with very large masking rate (50%), can slightly reduce the risk of the reference attack but can increase the risks of other attacks. By varying the weight _α_ , DuoLearn offers an adjustable trade-off between privacy protection and language modeling performance. DuoLearn largely dominates DPSGD and improves the language modeling performance by around 10% with the ideal privacy protection against MIAs.

## **DuoLearn with out-of-domain reference models.**
To examine the influence of the distribution gap in the reference model, we replace the in-domain trained reference model with the original pretrained base model. Figure 5 depicts the language modeling performance and privacy risks in this study. DuoLearn with an out-of-domain reference model can reduce the privacy risks but yield a significant gap in language modeling performance compared to DuoLearn using an in-domain reference model. **DuoLearn without Unlearning.

## **2.3 Defenses Against MIAs**
The second popular approach conducts training/fine-tuning with Differentially-Private Stochastic Gradient Descent (DPSGD). Li et al. (2022b); Yu et al. (2022); Li et al. (2024b); Amit et al. (2024) show LLMs are strong differentially private learners. Lowy et al. (2024) theoretically prove that DP with a loose privacy budget can defend against MIAs.

## **1 Introduction**
Even though the classic differentially private (DP) training algorithm (Abadi et al., 2016) provides a strong defense, this approach comes at the inevitable cost of increased computation and reduced utility (Li et al., 2022a; Bu et al., 2023b), which may not be desirable when the model trainer serves as the defender.

