## 4 Multilingual Corpora
The GPT-3 (Brown et al., 2020b), based on the transformer architecture, demonstrates strong contextual learning abilities with pre-training using only large amounts of unlabeled data. However, it still shows significant gaps in areas such as value alignment.
The powerful capabilities of ChatGPT arise from quality data used in supervised fine-tuning and intense RLHF (Ouyang et al., 2022b).

## 4.2 Multilingual Alignment Datasets
In this section, we introduce the datasets for so-called alignment. Alignment is an important research topic as pre-training enables models to acquire knowledge, while alignment allows models to follow instructions and align to human preferences and ethics. The alignment process for MLLMs is usually divided into two stages: Supervised Fine-Tuning (SFT) and Reinforcement Learning from Human Feedback (RLHF).

## 9.2 MLLMs for Computer Science
ChatGPT and GPT-4 are advanced language models developed by OpenAI. They utilize Reinforcement Learning with Human Feedback (RLHF) to enhance their program synthesis capabilities. These models have demonstrated proficiency in code generation tasks, often surpassing human-level performance.

## 4 Multilingual Corpora
Training MLLMs typically involves three major stages: pre-training, supervised fine-tuning (SFT), and reinforcement learning from human feedback (RLHF).
Pre-training requires vast amounts of unlabeled, raw text, while SFT and RLHF occur during the alignment phase.

## 6.1.2 Preference Tuning
Currently, two primary techniques are used for preference tuning: Reinforcement Learning from Human Feedback (RLHF) (Ziegler et al., 2019; Stiennon et al., 2020; Nakano et al., 2021; Ouyang et al., 2022b) and Direct Preference Optimization (DPO) (Rafailov et al., 2023).

## 1 Introduction
The rapid adoption of ChatGPT (OpenAI, 2022), attracting over 100 million users in just two months, has highlighted the transformative potential of LLMs. Their capabilities, including natural text generation, code generation and tool usage, coupled with their surprisingly strong multilingual abilities, have both triggered enthusiasm and critical questions (Zhang et al., 2024c; Tars et al., 2022).

## 6.1.2 Preference Tuning
Consequently, the training objective of DPO can be derived from Eq. 5 by minimizing the following objective:

| (6) | 

Apart from RLHF and DPO, there has been a surge of preference tuning approaches proposed in recent years, including IPO (Azar et al., 2024), PRO (Song et al., 2024), RRHF (Yuan et al., 2023b), KTO (Ethayarajh et al., 2024), and SLiC-HF (Zhao et al., 2023), among others (Wu et al., 2024b; Meng et al., 2024; Xiong et al., 2024).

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

## 2 Related Work
Beyond foundational training, instruction tuning has become crucial for aligning LLMs with human intent. In a multilingual context, this extends to cross-lingual instruction following and explicit alignment mechanisms. Cahyawijaya et al. (2023) demonstrates the effectiveness of continual cross-lingual instruction tuning for aligning languages, while Tanwar et al. (2023) emphasizes the role of alignment in boosting cross-lingual in-context learning.

## 4 Multilingual Corpora
Subsequently, skillful chat models such as the Qwen-Chat series (Bai et al., 2023a), LLaMA-Chat series (Touvron et al., 2023a), and Baichuan 2-Chat series (Yang et al., 2023a) have emerged, all having undergone both SFT and RLHF.
Consequently, gathering, preparing, curating and handling data deserves and has gained substantial research, as witnessed by the expanding ELRA Language Resources Association’s LREC conferences,333https://www.elra.info/elra-events/lrec/ among others.

## References
*CoRR*, abs/2311.09071, 2023a. doi: 10.48550/ARXIV.2311.09071. URL https://doi.org/10.48550/arXiv.2311.09071.
- 
Yuan et al. (2023b)
Zheng Yuan, Hongyi Yuan, Chuanqi Tan, Wei Wang, Songfang Huang, and Fei Huang.
RRHF: rank responses to align language models with human feedback without tears.
*CoRR*, abs/2304.05302, 2023b. doi: 10.48550/ARXIV.2304.05302. URL https://doi.org/10.48550/arXiv.2304.05302.
- 
Yue et al. (2023a)

## References
Bayling: Bridging cross-lingual alignment and instruction following through interactive translation for large language models.
*CoRR*, abs/2306.10968, 2023c. doi: 10.48550/ARXIV.2306.10968. URL https://doi.org/10.48550/arXiv.2306.10968.
- 
Zhang et al. (2023d)
Shengyu Zhang, Linfeng Dong, Xiaoya Li, Sen Zhang, Xiaofei Sun, Shuhe Wang, Jiwei Li, Runyi Hu, Tianwei Zhang, Fei Wu, and Guoyin Wang.
Instruction tuning for large language models: A survey.

## 4.2.2 RLHF data
The RLHF datasets, also known as the preference datasets, typically includes dialogue in the form of inputs and outputs, with each output containing preference information from other models or human feedback.

Compared to SFT data, the cost for RLHF data is much higher. It is estimated that LLama 2 (Touvron et al., 2023d) spent around $8 million to annotate its RLHF dataset.242424https://www.interconnects.ai/p/llama-2-from-meta?sd=pf

## 9.1 MLLMs for Biology and Medicine
IvyGPT (Wang et al., 2023b), a model based on LLaMA, has been trained and fine-tuned using over 300,000 high-quality medical question-answer (QA) instances and reinforced learning from human feedback (RLHF). It demonstrates strong multi-turn dialogue capabilities, providing more detailed and human-like diagnostic and treatment responses.

## References
Instruct-align: Teaching novel languages with to llms through alignment-based cross-lingual instruction.
*CoRR*, abs/2305.13627, 2023. doi: 10.48550/ARXIV.2305.13627. URL https://doi.org/10.48550/arXiv.2305.13627.
- 
Cai et al. (2024)
Zheng Cai, Maosong Cao, Haojiong Chen, Kai Chen, Keyu Chen, Xin Chen, Xun Chen, Zehui Chen, Zhi Chen, Pei Chu, et al.
Internlm2 technical report.
*arXiv preprint arXiv:2403.17297*, 2024.
- 
Cao et al. (2023a)

## References
Xu et al. (2024b)
Nuo Xu, Jun Zhao, Can Zu, Sixian Li, Lu Chen, Zhihao Zhang, Rui Zheng, Shihan Dou, Wenjuan Qin, Tao Gui, Qi Zhang, and Xuanjing Huang.
Advancing translation preference modeling with RLHF: A step towards cost-effective solution.
*CoRR*, abs/2402.11525, 2024b. doi: 10.48550/ARXIV.2402.11525. URL https://doi.org/10.48550/arXiv.2402.11525.
- 
Xu et al. (2023d)
Shaoyang Xu, Junzhuo Li, and Deyi Xiong.

## 9.3 MLLMs for Mathematics
WizardMath (Luo et al., 2023a) combines reinforcement learning with math-specific instruction data to enhance the abilities of LLMs in mathematical reasoning. It surpasses advanced models such as ChatGPT, Claude Instant-1, PaLM-2, and Minerva on the GSM8K dataset.

## 2 Related Work
Ahuja et al. (2024) explores sample-efficient multilingual instruction fine-tuning via guided prompting. A broader perspective on enhancing multilingual capabilities and alignment strategies is provided by Zhao et al. (2024), collectively emphasizing the move towards task-oriented instruction following and robust cross-lingual alignment.

## 4 Multilingual Corpora
In this section, we will introduce the pre-training and alignment data for MLLMs separately. For the alignment phase, we will discuss SFT data and RLHF data in detail.

## Multilingual Preference Tuning
Subsequently, ChatGPT was used to translate both instructions and responses into 26 languages. After translation, the 52K dataset for each language was first used to perform instruction tuning on MLLMs. Then, 42K instructions were fed into the instruction-tuned model to sample responses. Finally, ChatGPT was employed to translate the obtained responses back into English and rank preferences, resulting in the final preference data.

