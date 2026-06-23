## 4 Multilingual Corpora
Subsequently, skillful chat models such as the Qwen-Chat series (Bai et al., 2023a), LLaMA-Chat series (Touvron et al., 2023a), and Baichuan 2-Chat series (Yang et al., 2023a) have emerged, all having undergone both SFT and RLHF.
Consequently, gathering, preparing, curating and handling data deserves and has gained substantial research, as witnessed by the expanding ELRA Language Resources Association’s LREC conferences,333https://www.elra.info/elra-events/lrec/ among others.

## References
Long Ouyang, Jeffrey Wu, Xu Jiang, Diogo Almeida, Carroll L. Wainwright, Pamela Mishkin, Chong Zhang, Sandhini Agarwal, Katarina Slama, Alex Ray, John Schulman, Jacob Hilton, Fraser Kelton, Luke Miller, Maddie Simens, Amanda Askell, Peter Welinder, Paul F. Christiano, Jan Leike, and Ryan Lowe.
Training language models to follow instructions with human feedback.

## Static Reasoning
The model uses English for processing and integrates multilingual knowledge through specific structures in the intermediate layers. Near the output layer, the information is converted back to the original input language.

Additionally, some studies interpret the intermediate process as encoding into a conceptual space, noting that the model appears to think in concepts that favor English, as the English space seems to be closer to this conceptual space than other languages spaces (Wendler et al., 2024).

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

## 1 Overview
One of our main findings was that the 460-million-parameter version of our native models (the TeenyTinyLlama pair) outperformed some multilingual models (e.g., Bloom 1b7 (workshop2022bloom)) while approaching others (e.g., Qwen (bai2023qwen)).

## References
Xin Men, Xin Yu, Xuehai Pan, Yanjun Shen, Yiding Wang, Yiyu Li, Youxin Jiang, Yuchen Gao, Yupeng Zhang, Zenan Zhou, and Zhiying Wu.
Baichuan 2: Open large-scale language models.
*CoRR*, abs/2309.10305, 2023a. doi: 10.48550/ARXIV.2309.10305. URL https://doi.org/10.48550/arXiv.2309.10305.
- 
Yang et al. (2023b)
Aiyuan Yang, Bin Xiao, Bingning Wang, Borong Zhang, Ce Bian, Chao Yin, Chenxu Lv, Da Pan, Dian Wang, Dong Yan, et al.
Baichuan 2: Open large-scale language models.

## Static Reasoning
Existing studies suggest that the layers closest to a model’s input or output exhibit more language-specific behaviors than the layers in the middle (Bhattacharya & Bojar, 2023). For instance, Zhao et al. (2024c) summarized the multilingual workflow of an MLLM by observing changes in the ratio of languages between layers. In this workflow, multilingual inputs are converted to English near the input layer.

## References
Viet Dac Lai, Chien Van Nguyen, Nghia Trung Ngo, Thuat Nguyen, Franck Dernoncourt, Ryan A. Rossi, and Thien Huu Nguyen.
Okapi: Instruction-tuned large language models in multiple languages with reinforcement learning from human feedback.

## References
Long Ouyang, Jeffrey Wu, Xu Jiang, Diogo Almeida, Carroll Wainwright, Pamela Mishkin, Chong Zhang, Sandhini Agarwal, Katarina Slama, Alex Ray, et al.
Training language models to follow instructions with human feedback.
*Advances in neural information processing systems*, 35:27730–27744, 2022a.
- 
Ouyang et al. (2022b)

## **References**
- Yupeng Chang, Xu Wang, Jindong Wang, Yuan Wu, Linyi Yang, Kaijie Zhu, Hao Chen, Xiaoyuan Yi, Cunxiang Wang, Yidong Wang, Wei Ye, Yue Zhang, Yi Chang, Philip S. Yu, Qiang Yang, and Xing Xie. 2024. A survey on evaluation of large language models. _ACM Trans. Intell. Syst. Technol._ , 15(3).

## References
Marta R Costa-jussà, James Cross, Onur Çelebi, Maha Elbayad, Kenneth Heafield, Kevin Heffernan, Elahe Kalbassi, Janice Lam, Daniel Licht, Jean Maillard, et al.
No language left behind: Scaling human-centered machine translation.
*arXiv preprint arXiv:2207.04672*, 2022.
- 
Cui et al. (2023a)
Ganqu Cui, Lifan Yuan, Ning Ding, Guanming Yao, Wei Zhu, Yuan Ni, Guotong Xie, Zhiyuan Liu, and Maosong Sun.
Ultrafeedback: Boosting language models with high-quality feedback.

## 1 Introduction
Since then, a series of multilingual pre-trained language models, including XLM (Conneau & Lample, 2019a), mBART (Liu et al., 2020), among many others, have been proposed, broadening the potential of multilingual modeling. Researchers no longer viewed multilingual processing as an extension of machine translation but rather as a holistic ability to understand and handle meaning across languages.

## References
Sanchit Ahuja, Divyanshu Aggarwal, Varun Gumma, Ishaan Watts, Ashutosh Sathe, Millicent Ochieng, Rishav Hada, Prachi Jain, Maxamed Axmed, Kalika Bali, and Sunayana Sitaram.
MEGAVERSE: benchmarking large language models across languages, modalities, models and tasks.
*CoRR*, abs/2311.07463, 2023b. doi: 10.48550/ARXIV.2311.07463. URL https://doi.org/10.48550/arXiv.2311.07463.
- AI@Meta (2024) AI@Meta. Llama 3 model card. 2024. URL https://github.com/meta-llama/llama3/blob/main/MODEL_CARD.md.
-

## 6.2 Direct Multilingual Tuning
The majority of these efforts involve direct multilingual instruction tuning, enabling MLLMs to follow instructions in multiple languages (Lai et al., 2023b; Li et al., 2023d; Muennighoff et al., 2023b; Chen et al., 2023f; Shaham et al., 2024b; Wei et al., 2023; Nguyen et al., 2023b; Ji & Chen, 2024; Kew et al., 2023; Chen et al., 2024b; Shen et al., 2024b; Chirkova & Nikoulina, 2024; Üstün et al., 2024; Weber et al., 2024), while others focus on multilingual preference tuning, aligning MLLMs with human

## 6.3.2 Cross-Lingual Tuning
In (Chai et al., 2024b), cross-lingual signals are introduced by specifying instructions in non-English languages and responses in English. Certain tokens in the non-English instructions may be replaced with English to construct code-switched instructions.

## 3 Architectures
As large language models can excel in English, their performance varies though across the other languages. Accordingly, there is a growing need to advance multilingual large language models in order to ensure a balanced performance across a broader range of languages. Against this context, the goal of the present section is to provide a thorough examination of both LLMs and MLLMs.

## 6.3.2 Cross-Lingual Tuning
Other works promote cross-lingual alignment by enhancing the cross-lingual consistency of model responses. When responses are required to be in English, the Cross-lingual Distillation method introduced by Chai et al. (2024b) minimizes the difference between generated English responses when inputs are in different languages.

## 2.1 Language Specialization
While most LLM development has focused on English, due to its abundant resources and research attention, several studies have shown that specializing models in a target language can yield substantial performance gains, particularly on benchmarks in that language [Gogoulou et al.,, 2024; Almeida et al.,, 2024; Abonizio et al.,, 2024; Pipatanakul et al.,, 2023; Bai et al.,, 2023; Martins et al.,, 2024; Nguyen et al.,, 2023].

## 1 Overview
However, the open-weight multilingual landscape has evolved dramatically, and achieving performance on par with current state-of-the-art multilingual LLMs—such as Qwen3 (yang2025qwen3)—has become increasingly challenging, prompting us to rethink and redesign our approaches to developing language models tailored to specific linguistic domains.

## Dialogue Evaluation
With MLLMs, dialogues are supported in more than one languages, being thus important to evaluate dialogues for different languages.

