## H.2.2 Optimizations
We implement several optimization techniques to maximize training efficiency:

## 6.4.2 Machine Translation
Then, they performed translation instruction tuning on a small scale (e.g., 58K) but with high-quality parallel data.

Other studies (Li et al., 2023e; Zhu et al., 2024a) conducted detailed analyses on multilingual translation instruction tuning, taking into account factors such as language similarity, the volume of pre-training and instruction tuning data, and the translation directions.

## 4.1 Multilingual Pre-training Datasets
Pre-training is the most time-consuming and resource-intensive stage during a typical MLLMs training.
Compared to alignment data, the amount of pre-training data tends to be much larger. Qwen (Bai et al., 2023a) has undergone pre-training on 2 to 3 trillion tokens, Baichuan 2 (Yang et al., 2023a) on 2.6 trillion tokens, and the LLaMA 3444https://ai.meta.com/blog/meta-llama-3 model on 15 trillion tokens.

## 3.4 Data Ablation Study
Even with a much smaller compute budget (46B tokens) compared to other models (e.g., Curió seen 1 trillion tokens of pretraining and 150 billion tokens of continual pretraining, Llama-3.2-1B seen 9 trillion tokens of pretraining), the models trained on GigaVerbo-v2 and GigaVerbo-v2 Synth achieve competitive performance across all evaluated benchmarks (see Appendix E).

## 4.2 Evaluation Results
These efficiency gains compound across pretraining, fine-tuning, and inference, making our tokenizer a cost-effective option for Portuguese language modeling.

## 1 Introduction
Another prominent method is alignment using low-resource supervised fine-tuning (SFT) and preference tuning, where models are trained on specific downstream tasks and human feedback to better adhere to user intent and safety guidelines in the low-resource language Li et al. (2024); Toraman (2024). The data for these alignment processes is typically curated using synthetic data generation methods, with translation of high-resource data being a common strategy Qin et al. (2024).

## 1 Introduction
Through this comprehensive analysis, we demonstrate that LLM-based selective translation offers a practical and robust solution for multilingual alignment, substantially improving the performance of LLMs in low-resource settings and moving toward more linguistically inclusive AI systems. Throughout this study, "LLM translation" specifically refers to translations produced by Llama-3.1-405B.

## 8.6 Compute-Performance Tradeoff
Figure 6 plots aggregate NPM against total compute (, where is the parameter count and is the total number of tokens processed, including both pretraining and continual pretraining). These results underscore the cost-effectiveness of continual pretraining as a strategy for adapting strong multilingual foundations to low-resource languages: rather than training from scratch, a modest additional investment on top of a well-pretrained base yields substantial gains.

## 11 Conclusion
Our pretraining and continual pretraining strategies demonstrate that carefully curated, language-specific data pipelines and efficient tokenization can yield models that outperform or match multilingual baselines. In particular, Tucano2-qwen-3.7B-Instruct achieves the highest Knowledge & Reasoning score among all models in the 3–4B parameter range, while Tucano2-qwen-3.7B-Think produces chain-of-thought reasoning entirely in Portuguese, a capability largely absent from prior open Portuguese models.

## Multilingual Instruction Tuning
SeaLLMs (Nguyen et al., 2023b), in turn, focused on nine Southeast Asian languages. To address the scarcity of Southeast Asian data (3.3%) in their instruction dataset, they adopted a hybrid training strategy, merging the instruction data with multilingual pre-training data to achieve more balanced language ratios.

## 7.6 Toward Continual Pretraining
While models like Sabiá and Curió have reported significant performance gains, other efforts have shown only modest improvements or even performance degradation on certain tasks (cruzcastaneda2025amadeusverbotechnicalreportpowerful; gaia-gemma-3-4b-2025). These mixed results suggest that continual pretraining is not guaranteed to succeed when applied naively, and that careful design of data mixtures, learning rate schedules, and training duration is critical for effective adaptation.

## **5.6 Pretraining**
and codebase developed by Sanyal et al. (2024)[4] . The pretraining corpus is collected from various sources and domains, including arXiv, books, Common Crawl, GitHub, StackExchange, and Wikipedia (Weber et al., 2024). To train the reference model, we use 10% of the data. Table 3 presents the performance of DuoLearn in this pretraining. Generally, DuoLearn successfully mitigates the MIA risk, reducing AUC from 0.9 to 0.55 and TPR at 1% FPR from 0.4 to 0.04, with minimal degradation on the model performance.

## 6.4.2 Machine Translation
However, it has been observed that using excessive parallel data (e.g., 5M or 20M) for translation task training on well pre-trained MLLMs can have adverse effects, potentially due to catastrophic forgetting (Xu et al., 2023b). To address this issue, Xu et al. (2023b) proposed a two-stage fine-tuning approach. Initially, they conducted continual pre-training on the languages involved in the translation task to enhance MLLMs’ proficiency in those languages.

## 1 Introduction
Given the high computational cost of training LLMs from scratch, our approach in this work emphasizes continual pretraining from open-weight models. We study how different data selection methods and preprocessing strategies influence performance when transitioning a model extensively trained in English [Zhang et al.,, 2024] to a new language like Portuguese. This setup enables us to evaluate the effects of data quality on model adaptation [Gogoulou et al.,, 2024].

Our main contributions are as follows:

## **6 Conclusion**
> 4Following this setting and due to limited computing resources, we use a batch size of 8 which is much smaller than practical pretraining. All methods implement the same learning rate and are evaluated at their 25K-th iteration. 

**==> picture [219 x 155] intentionally omitted <==**

## **References**
- Jingyang Zhang, Jingwei Sun, Eric Yeats, Yang Ouyang, Martin Kuo, Jianyi Zhang, Hao Frank Yang, and Hai Li. 2025. Min-k%++: Improved baseline for pretraining data detection from large language models. In _The Thirteenth International Conference on Learning Representations_ .

## 6.1.3 Continual Pre-training
Pre-trained MLLMs can be further adapted to specific objectives through methods such as instruction tuning and preference tuning. Continual pre-training serves as an intermediary step between the initial pre-training and task-specific fine-tuning, adapting MLLMs’ general knowledge to specific domains or integrating entirely new knowledge (Shi et al., 2024a; Mu et al., 2024b; Li et al., 2024f). This process enhances the adaptability of MLLMs to specific tasks, thereby improving task performance.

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

## Abstract
Using a continual pretraining setup, we study how different data selection and preprocessing strategies affect LLM performance when transitioning a model originally trained in English to another language. Our findings demonstrate the value of language-specific filtering pipelines, including classifiers for education, science, technology, engineering, and mathematics (STEM), as well as toxic content.

## **5.6 Pretraining**
Table 3: Comparison of Methods on Evaluation Loss, Privacy Metrics, and Training Time for pretraining.

