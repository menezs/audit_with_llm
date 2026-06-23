## 1 Introduction
A common and seemingly straightforward approach to address this data scarcity is to translate existing high-resource (e.g., English) alignment datasets into the target low-resource language. Nevertheless, conventional machine translation techniques frequently fall short. They often struggle to accurately preserve crucial non-translatable elements such as code snippets, complex mathematical expressions, and structured formats like JSON, leading to corrupted or functionally incorrect data.

## Abstract
A common workaround is to translate existing English alignment data; however, standard translation techniques often fail to preserve critical elements such as code, mathematical expressions, and structured formats like JSON. In this work, we investigate LLM-based selective translation, a technique that selectively translates only the translatable parts of a text while preserving non-translatable content and sentence structure.

## 1 Introduction
Another prominent method is alignment using low-resource supervised fine-tuning (SFT) and preference tuning, where models are trained on specific downstream tasks and human feedback to better adhere to user intent and safety guidelines in the low-resource language Li et al. (2024); Toraman (2024). The data for these alignment processes is typically curated using synthetic data generation methods, with translation of high-resource data being a common strategy Qin et al. (2024).

## 6.4.2 Machine Translation
Although commonly used to enhance MLLMs’ translation capabilities, translation instruction tuning is regarded as having certain limitations. On the one hand, the quality of translation instruction data can restrict the performance of MLLMs (Xu et al., 2024a).

## 6.4.2 Machine Translation
On the other hand, MLLMs fine-tuned with translation instructions may overlook specific contextual knowledge, forget instructions, and consequently encounter issues such as hallucinations, over-translation or translation omissions (Wu et al., 2024c; Zeng et al., 2024; Chen et al., 2023a).

To address these challenges, some efforts have opted for preference tuning to further enhance the translation capabilities of MLLMs.

## 3.2 Selective Translation
Conventional translation of SFT or DPO data typically involves translating entire text segments without specific consideration for their inherent structure or non-linguistic components. This approach, while broadly useful for general text, often faces significant limitations when applied to specialized datasets crucial for LLM alignment.

## 6.4.2 Machine Translation
Then, they performed translation instruction tuning on a small scale (e.g., 58K) but with high-quality parallel data.

Other studies (Li et al., 2023e; Zhu et al., 2024a) conducted detailed analyses on multilingual translation instruction tuning, taking into account factors such as language similarity, the volume of pre-training and instruction tuning data, and the translation directions.

## 1 Introduction
To address these limitations, we systematically investigate LLM-based selective translation, an approach that intelligently translates only the linguistically appropriate portions of a prompt while preserving non-translatable content and maintaining overall sentence structure. This method leverages the reasoning capabilities of LLMs to distinguish between translatable and non-translatable segments, offering a more faithful and usable translation for alignment purposes.

## 2 Related Work
While existing research extensively covers continued pre-training, diverse fine-tuning strategies, and instruction-based alignment for LRLs, a systematic exploration of leveraging LLM-based selective translation as a primary alignment mechanism remains largely underexplored.

## 1 Introduction
This issue severely limits the utility of conventionally translated datasets for robust LLM alignment, particularly for tasks requiring precise understanding of structured or logical content.

## 3.2 Selective Translation
This approach, unlike conventional translation, prevents the corruption of critical content such as programming code, URLs, file paths, email addresses, highly formatted data (tables, lists), examples where meaning would be lost, special characters, mathematical symbols, technical abbreviations, and HTML/XML tags. By following precise rules, which are specified as part of the prompt, the LLM intelligently identifies and skips these specific segments, ensuring they remain unchanged in the output.

## 3.3 Quality Filtering
The process of generating translated data, particularly through LLM-based approaches, inherently introduces the risk of noisy or erroneous translations. Such noise can significantly impede the downstream alignment process of LLMs, potentially leading to the propagation of errors, reduced model performance, and a suboptimal learning experience for the target language. Therefore, a robust quality filtering mechanism is crucial to ensure that only high-fidelity translated samples are used for SFT or DPO.

## 2 Taxonomy and Roadmap
Section 4 discusses the training data for MLLMs. The pre-training stage requires large amounts of unlabeled text data, while the alignment stage requires supervised fine-tuning with parallel data and reinforcement learning with feedback data. In terms of pre-training data, we summarize the characteristics of various web data, book data, code data, and academic paper data.

## References
Bayling: Bridging cross-lingual alignment and instruction following through interactive translation for large language models.
*CoRR*, abs/2306.10968, 2023c. doi: 10.48550/ARXIV.2306.10968. URL https://doi.org/10.48550/arXiv.2306.10968.
- 
Zhang et al. (2023d)
Shengyu Zhang, Linfeng Dong, Xiaoya Li, Sen Zhang, Xiaofei Sun, Shuhe Wang, Jiwei Li, Runyi Hu, Tianwei Zhang, Fei Wu, and Guoyin Wang.
Instruction tuning for large language models: A survey.

## 6.4.2 Machine Translation
However, it has been observed that using excessive parallel data (e.g., 5M or 20M) for translation task training on well pre-trained MLLMs can have adverse effects, potentially due to catastrophic forgetting (Xu et al., 2023b). To address this issue, Xu et al. (2023b) proposed a two-stage fine-tuning approach. Initially, they conducted continual pre-training on the languages involved in the translation task to enhance MLLMs’ proficiency in those languages.

## 6.3.1 Translation-Assisted Tuning
Assuming the internal translation capability of MLLMs can facilitate cross-lingual alignment, Translation-Assisted Tuning methods define auxiliary translation-related tasks and combine them with original multilingual tuning. Such tasks involve machine translation (Ranaldi et al., 2023; Zhu et al., 2023b; 2024e; 2024f) or other variations (Zhang et al., 2023c; Cahyawijaya et al., 2023).

## 1 Introduction
- 
•
How does LLM-based selective translation of alignment data compare to conventional (vanilla) translation methods such as Google Cloud Translation (GCP) on the performance of the aligned model? 
- 
•
What is the optimal strategy for mixing original English alignment data with selectively translated target language data? Can translated data alone achieve effective alignment, or is the inclusion of English data indispensable? 
- 
•

## 6.3.1 Translation-Assisted Tuning
The most straightforward approach is to convert parallel data into translation instruction format and incorporate them to the original multilingual instruction data. While Ranaldi et al. (2023) focused on bilingual scenarios, Zhu et al. (2023b) initially explored the correlation between the scale of translation instructions and translation performance through bilingual training, which subsequently served as a reference for determining the allocation of translation instructions in multilingual settings.

## 6.3.2 Cross-Lingual Tuning
Without relying on auxiliary translation-related tasks, the approaches in Cross-Lingual Tuning reconstruct multilingual instruction tuning into a cross-lingual form, enhancing the cross-lingual alignment of MLLMs during instruction learning in a more integrated manner (Si et al., 2024).

## 6.4.2 Machine Translation
The lack of cross-lingual alignment may also affect machine translation. To enhance cross-lingual alignment, Gao et al. (2024) introduced XConST, which employs Kullback-Leibler (KL) regularization on semantically equivalent parallel sentences.

Furthermore, Mao & Yu (2024) initially utilized external tools to extract statistical word alignment signals and then trained MLLMs to discern these signals.

