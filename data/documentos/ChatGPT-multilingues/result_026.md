## 9.2 MLLMs for Computer Science
ChatGPT and GPT-4 are advanced language models developed by OpenAI. They utilize Reinforcement Learning with Human Feedback (RLHF) to enhance their program synthesis capabilities. These models have demonstrated proficiency in code generation tasks, often surpassing human-level performance.

## 4 Multilingual Corpora
The GPT-3 (Brown et al., 2020b), based on the transformer architecture, demonstrates strong contextual learning abilities with pre-training using only large amounts of unlabeled data. However, it still shows significant gaps in areas such as value alignment.
The powerful capabilities of ChatGPT arise from quality data used in supervised fine-tuning and intense RLHF (Ouyang et al., 2022b).

## 9.1 MLLMs for Biology and Medicine
IvyGPT (Wang et al., 2023b), a model based on LLaMA, has been trained and fine-tuned using over 300,000 high-quality medical question-answer (QA) instances and reinforced learning from human feedback (RLHF). It demonstrates strong multi-turn dialogue capabilities, providing more detailed and human-like diagnostic and treatment responses.

## 4.2.2 RLHF data
The RLHF datasets, also known as the preference datasets, typically includes dialogue in the form of inputs and outputs, with each output containing preference information from other models or human feedback.

Compared to SFT data, the cost for RLHF data is much higher. It is estimated that LLama 2 (Touvron et al., 2023d) spent around $8 million to annotate its RLHF dataset.242424https://www.interconnects.ai/p/llama-2-from-meta?sd=pf

## 4 Multilingual Corpora
Subsequently, skillful chat models such as the Qwen-Chat series (Bai et al., 2023a), LLaMA-Chat series (Touvron et al., 2023a), and Baichuan 2-Chat series (Yang et al., 2023a) have emerged, all having undergone both SFT and RLHF.
Consequently, gathering, preparing, curating and handling data deserves and has gained substantial research, as witnessed by the expanding ELRA Language Resources Association’s LREC conferences,333https://www.elra.info/elra-events/lrec/ among others.

## 4 Multilingual Corpora
Training MLLMs typically involves three major stages: pre-training, supervised fine-tuning (SFT), and reinforcement learning from human feedback (RLHF).
Pre-training requires vast amounts of unlabeled, raw text, while SFT and RLHF occur during the alignment phase.

## 4.2.1 Datasets for Supervised Fine-Tuning
SFT involves inputting diverse instructions and producing the respective outputs that align with human preferences.

Two data-related factors influence the effectiveness of instruction fine-tuning. First, data quality: high-quality data is more effective than larger quantities of data (Touvron et al., 2023d). Second, the diversity of instructions: a richer variety of instruction types tend to better help the alignment of the models.

## 4 Multilingual Corpora
In this section, we will introduce the pre-training and alignment data for MLLMs separately. For the alignment phase, we will discuss SFT data and RLHF data in detail.

## 1 Introduction
The rapid adoption of ChatGPT (OpenAI, 2022), attracting over 100 million users in just two months, has highlighted the transformative potential of LLMs. Their capabilities, including natural text generation, code generation and tool usage, coupled with their surprisingly strong multilingual abilities, have both triggered enthusiasm and critical questions (Zhang et al., 2024c; Tars et al., 2022).

## 6.1.2 Preference Tuning
Consequently, the training objective of DPO can be derived from Eq. 5 by minimizing the following objective:

| (6) | 

Apart from RLHF and DPO, there has been a surge of preference tuning approaches proposed in recent years, including IPO (Azar et al., 2024), PRO (Song et al., 2024), RRHF (Yuan et al., 2023b), KTO (Ethayarajh et al., 2024), and SLiC-HF (Zhao et al., 2023), among others (Wu et al., 2024b; Meng et al., 2024; Xiong et al., 2024).

## 6.1.2 Preference Tuning
Currently, two primary techniques are used for preference tuning: Reinforcement Learning from Human Feedback (RLHF) (Ziegler et al., 2019; Stiennon et al., 2020; Nakano et al., 2021; Ouyang et al., 2022b) and Direct Preference Optimization (DPO) (Rafailov et al., 2023).

## 4.2 Multilingual Alignment Datasets
In this section, we introduce the datasets for so-called alignment. Alignment is an important research topic as pre-training enables models to acquire knowledge, while alignment allows models to follow instructions and align to human preferences and ethics. The alignment process for MLLMs is usually divided into two stages: Supervised Fine-Tuning (SFT) and Reinforcement Learning from Human Feedback (RLHF).

## 9.1 MLLMs for Biology and Medicine
HuatuoGPT (Zhang et al., 2023b) leverage both distilled data from ChatGPT and real-world data from doctors in the supervised fine-tuned stage.

## 9 Post-Training
After developing our base models, we proceed to the post-training phase, which comprises two stages: Supervised Fine-Tuning (SFT) and Preference Optimization (PO). SFT enhances instruction-following capabilities by fine-tuning on a large, diverse set of instruction-response pairs in Portuguese. PO further refines alignment by explicitly capturing both quality-focused (helpfulness and reasoning) and safety-focused (refusal and risk mitigation) signals.

## References
Xu et al. (2024b)
Nuo Xu, Jun Zhao, Can Zu, Sixian Li, Lu Chen, Zhihao Zhang, Rui Zheng, Shihan Dou, Wenjuan Qin, Tao Gui, Qi Zhang, and Xuanjing Huang.
Advancing translation preference modeling with RLHF: A step towards cost-effective solution.
*CoRR*, abs/2402.11525, 2024b. doi: 10.48550/ARXIV.2402.11525. URL https://doi.org/10.48550/arXiv.2402.11525.
- 
Xu et al. (2023d)
Shaoyang Xu, Junzhuo Li, and Deyi Xiong.

## 6.1.1 Instruction Tuning
The pioneering work on instruction tuning involves fine-tuning MLLMs on instructions paraphrased from samples of various NLP tasks, which substantially enhances the performance of MLLMs on unseen tasks (Wei et al., 2022; Sanh et al., 2022a). However, fine-tuning MLLMs solely on data from NLP tasks can result in models that excel at completing these tasks rather than effectively interacting with humans.

## References
Doctorglm: Fine-tuning your chinese doctor is not a herculean task.
*CoRR*, abs/2304.01097, 2023. doi: 10.48550/ARXIV.2304.01097. URL https://doi.org/10.48550/arXiv.2304.01097.
- Xiong et al. (2024) Wei Xiong, Hanze Dong, Chenlu Ye, Ziqi Wang, Han Zhong, Heng Ji, Nan Jiang, and Tong Zhang. Iterative preference learning from human feedback: Bridging theory and practice for rlhf under kl-constraint, 2024. URL https://arxiv.org/abs/2312.11456.
- 
Xu et al. (2023a)

## 3.1 Model Alignment
Supervised Fine-Tuning (SFT): During SFT, the Nemotron-4-Mini-Hindi-4B-Base model is fine-tuned on a dataset of high-quality instruction-response pairs. The primary goal of this stage is to teach the model to follow instructions and generate coherent, relevant responses. For SFT, we utilize a mixed corpus comprising both the original English alignment dataset and its selectively translated Hindi counterpart.

## 6.4.2 Machine Translation
Then, they performed translation instruction tuning on a small scale (e.g., 58K) but with high-quality parallel data.

Other studies (Li et al., 2023e; Zhu et al., 2024a) conducted detailed analyses on multilingual translation instruction tuning, taking into account factors such as language similarity, the volume of pre-training and instruction tuning data, and the translation directions.

## 4.1.3 Datasets with Code and Articles
| Phoenix-sft-data-v1 (Chen et al., 2023e; d) | ✔ | 464K | multi | < 20% | 41% | 2023-05 | Phoenix | 
| SUPER-NATURAL INSTRUCTIONS (Wang et al., 2022) | ✔ | 1616 datasets | 55 | Little | Few | 2022-04 | Tk-Instruct | 
| xP3 (Muennighoff et al., 2023a) | ✔ | 82 datasets | 46 | 28% | 60% | 2022-11 | BLOOMz |

