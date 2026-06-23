## 5 Conclusion
This study systematically investigated LLM-based selective translation for aligning large language models to low-resource languages, with a specific focus on Hindi. Our experiments consistently demonstrated that this approach significantly enhances model performance compared to traditional GCP translation.

## 5 Conclusion
A key finding was the substantial accuracy improvement achieved by incorporating even a small quantity of selectively translated Hindi data. We also found that blending translated Hindi data with original English data is crucial for comprehensive alignment, leading to notable advancements in mathematical reasoning, instruction-following, and general Hindi language proficiency.

## Translation Evaluation
BLOOM’s translation abilities were evaluated in (Bawden & Yvon, 2023) by resorting to several datasets and exploring various prompting strategies. This evaluation focused on English-French and English-Hindi parallel corpora and utilized the Flores-101 dataset (Goyal et al., 2022). The empirical results indicate that few-shot prompting strategies significantly improve translation quality. However, translating low-resource languages remains challenging, even when the language is included in the training data.

## 4 Results and Discussion
The inclusion of Hindi data alongside English data during training significantly improves performance compared to training on English data alone. Even a small amount, specifically 20k Hindi samples, demonstrates a notable boost in accuracy. 
- 
–
As the quantity of Hindi data in the SFT datablend increases, the model’s accuracy continues to improve, reaching saturation around 60k samples. 
 
- 
–
- 
•

## Abstract
The results highlight the promise of selective translation as a practical and effective method for improving multilingual alignment in LLMs.

Aligning Large Language Models to Low-Resource Languages through LLM-Based Selective Translation: A Systematic Study

Rakesh Paul, Anusha Kamath, Kanishk Singla, Raviraj Joshi Utkarsh Vaidya, Sanjay Singh Chauhan, Niranjan Wartikar NVIDIA {rapaul, anushak, kanishks, ravirajj, uvaidya schauhan, nwartikar}@nvidia.com

## 3.2 Selective Translation
Selective translation using LLMs is a technique where a Large Language Model is specifically instructed to translate only the linguistically adaptable portions of a given text, while meticulously preserving certain non-translatable elements.

## 3.1 Model Alignment
We use an English SFT corpus with approximately 200k examples, comprising various tasks as outlined in Adler et al. (2024). This mixed approach is crucial for retaining the model’s English capabilities, adapting it to Hindi’s linguistic nuances, and ensuring correct handling of non-translatable content like code and mathematical expressions across both languages.

## 1 Introduction
To address these limitations, we systematically investigate LLM-based selective translation, an approach that intelligently translates only the linguistically appropriate portions of a prompt while preserving non-translatable content and maintaining overall sentence structure. This method leverages the reasoning capabilities of LLMs to distinguish between translatable and non-translatable segments, offering a more faithful and usable translation for alignment purposes.

## 3.6 Evaluation Datasets
Direct translation of English datasets into Hindi often overlooks cultural nuances and linguistic structures, leading to grammatical errors and compounding inherent errors in the translation process. To address this, we adopt a multi-step approach incorporating human oversight to ensure accurate assessment of Hindi language capabilities. The following datasets were internally curated to benchmark the aligned models trained in this work.

## 4 Results and Discussion
Impact of English Alignment Data: Table 2 illustrates the impact of incorporating both English and Hindi data during SFT, as opposed to using only Hindi data. While it might seem desirable to align Hindi LLMs solely with the Hindi corpus, our findings indicate that the addition of English data significantly enhances the model’s capabilities in mathematics, instruction following, and overall Hindi language proficiency. 
- 
•

## 2 Related Work
Ogueji et al. (2021) indicates that even modest amounts of LRL exposure can yield significant improvements, while Hangya et al. (2022) delves into specific techniques within multilingual frameworks. Furthermore, the development of dedicated open-source LLMs for languages like Hindi, as exemplified by Choudhury et al. (2025), underscores the importance of tailored training on relevant LRL datasets.

## Abstract
A common workaround is to translate existing English alignment data; however, standard translation techniques often fail to preserve critical elements such as code, mathematical expressions, and structured formats like JSON. In this work, we investigate LLM-based selective translation, a technique that selectively translates only the translatable parts of a text while preserving non-translatable content and sentence structure.

## 3.1 Model Alignment
The alignment of multilingual large language models to low-resource languages is a critical step in bridging the performance gap observed between high-resource and low-resource settings. In this work, we employ a two-stage alignment process, Supervised Fine-Tuning (SFT) followed by Direct Preference Optimization (DPO). Both stages are designed to leverage the strengths of our selectively translated Hindi corpus alongside the original English corpus, ensuring a robust and multilingual alignment.

## 6.4.1 Adaptation to New Languages
Other studies extend the vocabulary and perform continual pre-training on different target languages, such as Korean (Kim et al., 2024a), Japanese (Fujii et al., 2024), or multiple languages (Lin et al., 2024; Nguyen et al., 2023a), and so forth.

Additionally, Kim et al. (2024a) proposed a seven-stage continuous pre-training strategy to enable LLMs to better learn new token representations.

Adaptation to new languages presents a significant challenge when data for the target languages are not available.

## 5 Conclusion
The superior fluency and consistent preference for selectively translated outputs, as judged by an LLM-based evaluator, further validate the efficacy of our method. These findings collectively highlight the immense potential of LLM-based selective translation in developing more linguistically inclusive and robust AI systems for low-resource environments.

## References
Enhancing multilingual capabilities of large language models through self-distillation from resource-rich languages.
*arXiv preprint arXiv:2402.12204*, 2024d.
- 
Zhang et al. (2023f)
Zhihan Zhang, Dong-Ho Lee, Yuwei Fang, Wenhao Yu, Mengzhao Jia, Meng Jiang, and Francesco Barbieri.
PLUG: leveraging pivot language in cross-lingual instruction tuning.
*CoRR*, abs/2311.08711, 2023f. doi: 10.48550/ARXIV.2311.08711. URL https://doi.org/10.48550/arXiv.2311.08711.
- 
Zhang et al. (2024e)

## 3.2 Selective Translation
Furthermore, unlike typical machine translation solutions that translate line by line, the selective translation approach used in this work processes the entire prompt or response at once, thereby maintaining crucial inter-sentence coherence. The goal is to produce naturally flowing translated sentences that maintain their original structure and accurately retain all functional or context-sensitive non-linguistic information.

## 6.3 Multilingual Tuning Augmented by Cross-Lingual Alignment
While direct multilingual tuning can enhance the multilingual capabilities of MLLMs to some extent, many approaches augment multilingual tuning with cross-lingual alignment to further improve cross-lingual transfer (Li et al., 2024c; Peng & Søgaard, 2024). They typically use English, the best resourced language, as the pivot language, aligning the understanding, reasoning, and generation capabilities of MLLMs in non-English languages with those in English.

## Static Reasoning
The model uses English for processing and integrates multilingual knowledge through specific structures in the intermediate layers. Near the output layer, the information is converted back to the original input language.

Additionally, some studies interpret the intermediate process as encoding into a conceptual space, noting that the model appears to think in concepts that favor English, as the English space seems to be closer to this conceptual space than other languages spaces (Wendler et al., 2024).

## 2.4 Continued Pretraining
This approach has gained popularity, being employed in specializing models in code [Roziere et al.,, 2023], medicine [Labrak et al.,, 2024; Chen et al.,, 2023] and law [Colombo et al.,, 2024; Wu et al.,, 2023].

Such specialization also occurs at language level. In special in the Portuguese context, Sabiá [Pires et al.,, 2023] showed that is possible to have considerable gains with a fraction of the computational resources using such strategy.

