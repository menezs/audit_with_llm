## 1 Introduction
Another prominent method is alignment using low-resource supervised fine-tuning (SFT) and preference tuning, where models are trained on specific downstream tasks and human feedback to better adhere to user intent and safety guidelines in the low-resource language Li et al. (2024); Toraman (2024). The data for these alignment processes is typically curated using synthetic data generation methods, with translation of high-resource data being a common strategy Qin et al. (2024).

## 6.1.2 Preference Tuning
Currently, two primary techniques are used for preference tuning: Reinforcement Learning from Human Feedback (RLHF) (Ziegler et al., 2019; Stiennon et al., 2020; Nakano et al., 2021; Ouyang et al., 2022b) and Direct Preference Optimization (DPO) (Rafailov et al., 2023).

## 6.1.2 Preference Tuning
Consequently, the training objective of DPO can be derived from Eq. 5 by minimizing the following objective:

| (6) | 

Apart from RLHF and DPO, there has been a surge of preference tuning approaches proposed in recent years, including IPO (Azar et al., 2024), PRO (Song et al., 2024), RRHF (Yuan et al., 2023b), KTO (Ethayarajh et al., 2024), and SLiC-HF (Zhao et al., 2023), among others (Wu et al., 2024b; Meng et al., 2024; Xiong et al., 2024).

## 7.3 Multilingualism Evaluation
Recent approaches to evaluating the multilingual capabilities of MLLMs involve testing them with evaluation datasets and assessing the generated text (Zhao et al., 2024d; Aggarwal et al., 2024). However, a deep understanding of MLLMs’ multilingualism remains underexplored.

## 6.1 Basic Tuning Strategies
Here we introduce foundational tuning techniques for adapting the general capabilities of MLLMs to specific objectives. These techniques also serve as the basis for multilingual tuning. They are: instruction tuning, preference tuning, and continual pre-training.

## 4.2.2 RLHF data
Consequently, publicly available preference datasets are relatively scarce, and multilingual preference datasets are even rarer. The main ones include Chatbot Arena Conversations and OASST1 pairwise RLHF reward.

OASST1 (Köpf et al., 2023) dataset comprises multi-turn conversations between humans and MLLMs, including human feedback on the dialogues. This dataset is structured in the form of dialogue trees, with a total of 161K dialogue trees containing 461K quality rates.

## 6.3 Multilingual Tuning Augmented by Cross-Lingual Alignment
It’s worth noting that multilingual tuning here generally refers to multilingual instruction tuning, as most approaches perform cross-lingual alignment at this stage. The only exception is the work done by She et al. (2024), which models cross-lingual alignment as a preference optimization problem.

## 2 Related Work
Beyond foundational training, instruction tuning has become crucial for aligning LLMs with human intent. In a multilingual context, this extends to cross-lingual instruction following and explicit alignment mechanisms. Cahyawijaya et al. (2023) demonstrates the effectiveness of continual cross-lingual instruction tuning for aligning languages, while Tanwar et al. (2023) emphasizes the role of alignment in boosting cross-lingual in-context learning.

## 6.2 Direct Multilingual Tuning
preferences across multiple languages (Lai et al., 2023b; Wu et al., 2024d; Shen et al., 2024b). These studies adopt significantly different approaches to collecting multilingual tuning data. Additionally, the research question of how to effectively stimulate cross-lingual transfer during the multilingual tuning process is widely discussed.

## 4.2 Multilingual Alignment Datasets
In this section, we introduce the datasets for so-called alignment. Alignment is an important research topic as pre-training enables models to acquire knowledge, while alignment allows models to follow instructions and align to human preferences and ethics. The alignment process for MLLMs is usually divided into two stages: Supervised Fine-Tuning (SFT) and Reinforcement Learning from Human Feedback (RLHF).

## 6.4 Enhancement of Specific Multilingual Abilities
The direct multilingual tuning and cross-lingual alignment discussed above serve as foundational strategies for enhancing MLLMs’ capabilities in multilingual instruction following, preference alignment and complex reasoning (Zhao et al., 2024e). Beyond this, there is interest in more multilingual abilities of MLLMs, including diverse capabilities of understanding and generation. Those specific multilingual abilities can be enhanced using particular techniques, which we will address here.

## 4 Multilingual Corpora
Training MLLMs typically involves three major stages: pre-training, supervised fine-tuning (SFT), and reinforcement learning from human feedback (RLHF).
Pre-training requires vast amounts of unlabeled, raw text, while SFT and RLHF occur during the alignment phase.

## 6.1.2 Preference Tuning
RLHF comprises three essential steps for training LLMs: (1) training LLMs with instruction tuning, also known as supervised fine-tuning; (2) training a reward model using preference data to predict human preferences; and (3) applying reinforcement learning to further train MLLMs from step 1, thereby enhancing the alignment between MLLMs and human preferences.

## Abstract
We show that adapting a model to the target language leads to performance improvements, reinforcing the importance of high-quality, language-specific data. While our case study focuses on Portuguese, our methods are applicable to other languages, offering insights for multilingual LLM development.

## 4.2.2 RLHF data
The RLHF datasets, also known as the preference datasets, typically includes dialogue in the form of inputs and outputs, with each output containing preference information from other models or human feedback.

Compared to SFT data, the cost for RLHF data is much higher. It is estimated that LLama 2 (Touvron et al., 2023d) spent around $8 million to annotate its RLHF dataset.242424https://www.interconnects.ai/p/llama-2-from-meta?sd=pf

## 6.2 Direct Multilingual Tuning
The majority of these efforts involve direct multilingual instruction tuning, enabling MLLMs to follow instructions in multiple languages (Lai et al., 2023b; Li et al., 2023d; Muennighoff et al., 2023b; Chen et al., 2023f; Shaham et al., 2024b; Wei et al., 2023; Nguyen et al., 2023b; Ji & Chen, 2024; Kew et al., 2023; Chen et al., 2024b; Shen et al., 2024b; Chirkova & Nikoulina, 2024; Üstün et al., 2024; Weber et al., 2024), while others focus on multilingual preference tuning, aligning MLLMs with human

## References
- Okapi: instruction-tuned large language models in multiple languages with reinforcement learning from human feedback. In Proceedings of EMNLP 2023 - System Demonstrations, Singapore, Y. Feng and E. Lefever (Eds.), pp. 318–327. External Links: Link, Document Cited by: §1.
- TACOMORE: leveraging the potential of llms in corpus-based discourse analysis with prompt engineering. External Links: 2412.10139, Link Cited by: §2, §5.3.

## 6.1.2 Preference Tuning
In contrast to instruction tuning, which involves training large language models with instructional prompts and their corresponding completions (Zhang et al., 2023d), preference tuning typically employs preference data. This data is generated by annotating the more preferred completion between two options (Bai et al., 2022) or by ranking completions according to human preference (Ouyang et al., 2022b).

## 6.4.2 Machine Translation
To build preference pairs, Xu et al. (2024a) employed different MLLMs to sample translation results, which were then scored by reference-free evaluation models.

To efficiently collect high-quality preference data, Xu et al. (2024b) aligned multilingual versions of books to acquire human translations, forming preference pairs alongside machine-generated translations.

## 6.3 Multilingual Tuning Augmented by Cross-Lingual Alignment
While direct multilingual tuning can enhance the multilingual capabilities of MLLMs to some extent, many approaches augment multilingual tuning with cross-lingual alignment to further improve cross-lingual transfer (Li et al., 2024c; Peng & Søgaard, 2024). They typically use English, the best resourced language, as the pivot language, aligning the understanding, reasoning, and generation capabilities of MLLMs in non-English languages with those in English.

