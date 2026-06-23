## 6.4.2 Machine Translation
To build preference pairs, Xu et al. (2024a) employed different MLLMs to sample translation results, which were then scored by reference-free evaluation models.

To efficiently collect high-quality preference data, Xu et al. (2024b) aligned multilingual versions of books to acquire human translations, forming preference pairs alongside machine-generated translations.

## 6.2 Direct Multilingual Tuning
preferences across multiple languages (Lai et al., 2023b; Wu et al., 2024d; Shen et al., 2024b). These studies adopt significantly different approaches to collecting multilingual tuning data. Additionally, the research question of how to effectively stimulate cross-lingual transfer during the multilingual tuning process is widely discussed.

## 6.3.2 Cross-Lingual Tuning
For multilingual responses, She et al. (2024) employed high-performing multilingual translation models (e.g., NLLB-600M-distilled) to compute cross-lingual consistency between non-English and English responses. They further framed cross-lingual alignment as a preference optimization problem, utilizing the computed cross-lingual consistency as rewards for preference tuning.

## References
Question translation training for better multilingual reasoning.
*CoRR*, abs/2401.07817, 2024f. doi: 10.48550/ARXIV.2401.07817. URL https://doi.org/10.48550/arXiv.2401.07817.
- 
Ziegler et al. (2019)
Daniel M. Ziegler, Nisan Stiennon, Jeffrey Wu, Tom B. Brown, Alec Radford, Dario Amodei, Paul F. Christiano, and Geoffrey Irving.
Fine-tuning language models from human preferences.
*CoRR*, abs/1909.08593, 2019. URL http://arxiv.org/abs/1909.08593.
- 
Ziemski et al. (2016)

## 6.3 Multilingual Tuning Augmented by Cross-Lingual Alignment
It’s worth noting that multilingual tuning here generally refers to multilingual instruction tuning, as most approaches perform cross-lingual alignment at this stage. The only exception is the work done by She et al. (2024), which models cross-lingual alignment as a preference optimization problem.

## 7.6 Toward Continual Pretraining
To bridge this capability gap, continual pretraining—adapting larger multilingual base models to Portuguese using our curated datasets—represents a promising direction for future work. This approach has been extensively explored in the Portuguese NLP literature (Pires_2023; almeida2024sabia2newgenerationportuguese; almeida2025buildinghighqualitydatasetsportuguese), though with varying degrees of success.

## Abstract
We show that adapting a model to the target language leads to performance improvements, reinforcing the importance of high-quality, language-specific data. While our case study focuses on Portuguese, our methods are applicable to other languages, offering insights for multilingual LLM development.

## References
The echoes of multilinguality: Tracing cultural value shifts during lm fine-tuning.
*CoRR*, abs/2405.12744, 2024. doi: 10.48550/ARXIV.2405.12744. URL https://doi.org/10.48550/arXiv.2405.12744.

## 6.1.2 Preference Tuning
Currently, two primary techniques are used for preference tuning: Reinforcement Learning from Human Feedback (RLHF) (Ziegler et al., 2019; Stiennon et al., 2020; Nakano et al., 2021; Ouyang et al., 2022b) and Direct Preference Optimization (DPO) (Rafailov et al., 2023).

## References
Slic-hf: Sequence likelihood calibration with human feedback.
*CoRR*, abs/2305.10425, 2023. doi: 10.48550/ARXIV.2305.10425. URL https://doi.org/10.48550/arXiv.2305.10425.
- 
Zhao et al. (2024c)
Yiran Zhao, Wenxuan Zhang, Guizhen Chen, Kenji Kawaguchi, and Lidong Bing.
How do large language models handle multilingualism?
*CoRR*, abs/2402.18815, 2024c. doi: 10.48550/ARXIV.2402.18815. URL https://doi.org/10.48550/arXiv.2402.18815.
- 
Zhao et al. (2024d)

## 1 Introduction
Another prominent method is alignment using low-resource supervised fine-tuning (SFT) and preference tuning, where models are trained on specific downstream tasks and human feedback to better adhere to user intent and safety guidelines in the low-resource language Li et al. (2024); Toraman (2024). The data for these alignment processes is typically curated using synthetic data generation methods, with translation of high-resource data being a common strategy Qin et al. (2024).

## Abstract
Experiments on a diverse set of models reveal performance variability across linguistic dimensions, highlighting the need for comprehensive, variety-sensitive benchmarks that support further development of tools in pt-PT111https://github.com/AMALIA-LLM/alba-benchmark.

ALBA: A European Portuguese Benchmark for 

Evaluating Language and Linguistic Dimensions in Generative LLMs

## European Portuguese Benchmarks.
Evaluation benchmarks for pt-PT have been developed using a variety of approaches. Some benchmarks are derived via MT from English resources; for example, PORTULAN ExtraGLUE Osório et al. (2024) builds on the GLUE Wang et al. (2019) and SuperGLUE Wang et al. (2020), enabling Portuguese models to be evaluated on tasks originally designed for English. Other benchmarks are manually translated to preserve subtle linguistic distinctions.

## References
Doctorglm: Fine-tuning your chinese doctor is not a herculean task.
*CoRR*, abs/2304.01097, 2023. doi: 10.48550/ARXIV.2304.01097. URL https://doi.org/10.48550/arXiv.2304.01097.
- Xiong et al. (2024) Wei Xiong, Hanze Dong, Chenlu Ye, Ziqi Wang, Han Zhong, Heng Ji, Nan Jiang, and Tong Zhang. Iterative preference learning from human feedback: Bridging theory and practice for rlhf under kl-constraint, 2024. URL https://arxiv.org/abs/2312.11456.
- 
Xu et al. (2023a)

## 6.2 Direct Multilingual Tuning
The majority of these efforts involve direct multilingual instruction tuning, enabling MLLMs to follow instructions in multiple languages (Lai et al., 2023b; Li et al., 2023d; Muennighoff et al., 2023b; Chen et al., 2023f; Shaham et al., 2024b; Wei et al., 2023; Nguyen et al., 2023b; Ji & Chen, 2024; Kew et al., 2023; Chen et al., 2024b; Shen et al., 2024b; Chirkova & Nikoulina, 2024; Üstün et al., 2024; Weber et al., 2024), while others focus on multilingual preference tuning, aligning MLLMs with human

## 1 Overview
Diverse SFT data. A large supervised fine-tuning collection spanning coding, tool calling, structured output, reasoning, and mathematics (GigaVerbo-v2 SFT). 
- 
• 
Dual-reasoning preference dataset. A new resource for preference optimization that captures complementary aspects of reasoning quality (GigaVerbo-v2 Preferences). 
- 
• 
Tucano 2 model family. Open Portuguese foundation models from 0.5B–3.5B parameters that outperform most prior Portuguese models of similar size (Tucano 2). 
- 
•

## 6.2.1 Multilingual Tuning Data Collection
Expanding the tuning of MLLMs into multilingual scenarios necessitates the collection of multilingual tuning data. Here, we’ll outline this process separately for multilingual instruction tuning and multilingual preference tuning.

## References
Instructalign: High-and-low resource language alignment via continual crosslingual instruction tuning.
In *Proceedings of the First Workshop in South East Asian Language Processing*, pages 55–78.
- 
Chang et al. (2024)
Tyler Chang, Catherine Arnett, Zhuowen Tu, and Ben Bergen. 2024.
When is multilinguality a curse? language modeling for 250 high-and low-resource languages.
In *Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing*, pages 4074–4096.
- 
Choudhury et al. (2025)

## References
Xu et al. (2024b)
Nuo Xu, Jun Zhao, Can Zu, Sixian Li, Lu Chen, Zhihao Zhang, Rui Zheng, Shihan Dou, Wenjuan Qin, Tao Gui, Qi Zhang, and Xuanjing Huang.
Advancing translation preference modeling with RLHF: A step towards cost-effective solution.
*CoRR*, abs/2402.11525, 2024b. doi: 10.48550/ARXIV.2402.11525. URL https://doi.org/10.48550/arXiv.2402.11525.
- 
Xu et al. (2023d)
Shaoyang Xu, Junzhuo Li, and Deyi Xiong.

## **2. Related Work**
Still, MT has progressed notably over the last few years; it can, we believe, be used to produce datasets that are useful as a proxy in assessing the comparative merits of different (monolingual) language models. 

Following this trend, some works have leveraged MT to produce corpora in Portuguese (Carvalho et al., 2021; Sousa et al., 2021). We leverage stateof-the-art MT in producing Portuguese variants of

