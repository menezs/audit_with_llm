## 8.2 Tokenizer Transplantation (OMP)
Using the mergekit-tokensurgeon utility (goddard2025arceesmergekittoolkitmerging), we transplant our 49K-token Portuguese-optimized tokenizer into three Qwen3 base models (0.6B, 1.7B, 4B). The vocabulary reduction from 151K to 49K removes approximately 68% of embedding parameters, yielding the Tucano2-qwen models: Tucano2-qwen-0.5B-Base (from Qwen3-0.6B-Base), Tucano2-qwen-1.5B-Base (from Qwen3-1.7B-Base), and Tucano2-qwen-3.7B-Base (from Qwen3-4B-Base).

## 10.4 Towards Efficient and Sustainable MLLMs
Research should prioritize developing more efficient training algorithms, including techniques like sparse training, pruning, and quantization, as well as exploring lightweight model architectures and model compression methods such as knowledge distillation. Furthermore, investigating hardware acceleration strategies, including specialized hardware and distributed training, can significantly reduce computational costs.

## 10.4 Towards Efficient and Sustainable MLLMs
Future research should focus on developing more efficient training algorithms, exploring model compression techniques, and investigating hardware acceleration strategies to make MLLMs more accessible and computationally sustainable. This includes exploring lightweight architectures, knowledge distillation methods, and distributed training strategies to reduce computational costs while maintaining performance.

## 4.2 Evaluation Results
These efficiency gains compound across pretraining, fine-tuning, and inference, making our tokenizer a cost-effective option for Portuguese language modeling.

## 6.1 Basic Tuning Strategies
Here we introduce foundational tuning techniques for adapting the general capabilities of MLLMs to specific objectives. These techniques also serve as the basis for multilingual tuning. They are: instruction tuning, preference tuning, and continual pre-training.

## 4.2 Evaluation Results
We evaluated our tokenizer alongside several recent multilingual and Portuguese-adapted models on a corpus of 600,000 Portuguese words. Table 1 presents a summary of key results. Our Tucano 2 tokenizer achieves the lowest fertility (1.51) and highest compression efficiency (2.88 characters per token), outperforming all compared tokenizers. Detailed evaluation results on mixed (Portuguese, English, and code) data, as well as compute cost estimates based on fertility values, are provided in Appendix F.

## 4 Tokenization
As previously noted in prior work (finardi2021berta; larcher2023cabrita; correa2024teenytinyllama), the efficiency of a tokenization scheme in compressing a given language directly affects the training cost of the corresponding language model. A tokenizer specifically tailored to a target domain can significantly reduce the number of tokens required to encode text (larcher2023cabrita; correa2024teenytinyllama), thereby reducing training time, inference latency, and computational costs.

## 8.2 Tokenizer Transplantation (OMP)
We adopt the Orthogonal Matching Pursuit (OMP) approach to training-free tokenizer transplantation (goddard2025trainingfreetokenizertransplantationorthogonal). OMP is a greedy sparse approximation algorithm that reconstructs each donor-model embedding as a -sparse linear combination of shared-token embeddings, then transfers the same coefficients to the target model’s embedding space.

## Appendix J Continual Pretraining: Details
This appendix provides supplementary material for the continual pretraining experiments described in Section 8, including OMP-based tokenizer transplantation results, hyperparameter configurations, data mixtures, per-benchmark evaluation results, and the full performance vs. compute breakdown.

## 2 Taxonomy and Roadmap
In terms of pre-training objectives, MLLMs use similar techniques to monolingual models, such as masked language modeling, but also explore novel objectives like translation language modeling to enhance cross-lingual abilities.

## 3.1 Dense Transformer
MLLMs like BLOOM (Le Scao et al., 2023) and PolyLM (Wei et al., 2023) use the GeLU activation function and vanilla layer normalization, as well as ALiBi instead of RoPE for position embeddings. These architectural differences are not specific to language, but rather general improvements. BLOOM also expanded the vocabulary size to 250K to reduce the risk of under-segmenting for multilingual purposes, whereas other monolingual LLMs from the same period used much smaller vocabulary sizes, typically around 32K.

## 1 Introduction
Other probable methods include cross-lingual transfer learning, where knowledge from high-resource languages is transferred to low-resource languages, and techniques like zero-shot or few-shot learning, which leverage the model’s inherent generalization capabilities to perform tasks with minimal or no explicit low-resource data Cahyawijaya et al. (2024); Lai et al. (2024).

## **5.1 Experiment Settings**
**==> picture [156 x 12] intentionally omitted <==**

_•_ Min-K (Shi et al., 2024) leverages top K tokens that have the lowest probabilities. 

**==> picture [219 x 30] intentionally omitted <==**

_•_ Zlib (Carlini et al., 2021a) calibrates the loss signal with the zlib compression size. 

**==> picture [136 x 12] intentionally omitted <==**

## Static Reasoning
The model uses English for processing and integrates multilingual knowledge through specific structures in the intermediate layers. Near the output layer, the information is converted back to the original input language.

Additionally, some studies interpret the intermediate process as encoding into a conceptual space, noting that the model appears to think in concepts that favor English, as the English space seems to be closer to this conceptual space than other languages spaces (Wendler et al., 2024).

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
Para mitigar esta limitação, “utilizámos exames nacionais PT-PT, criámos um ‘benchmark’ linguístico e traduzimos vários conjuntos de dados” com um modelo de tradução automática (MT) dedicado de alta qualidade. “A avaliação mostrou que o Amália supera todos os modelos de código aberto anteriores no PT-PT e muitos modelos ‘open-weight’ [que partilham os pesos (parâmetros treinados)]”, conclui o relatório técnico.

## 4.1 Training Procedure
- 
• 
Portuguese: 2,000,000 text samples (sourced from GigaVerbo-v2). 
- 
• 
English: 2,000,000 text samples (sourced from FineWeb Edu (penedo2024finewebdatasetsdecantingweb)). 
- 
• 
Code: 975,000 text samples, covering 36 programming languages (sourced from the Starcoder dataset (li2023starcodersourceyou)). 

The resulting tokenizer has a vocabulary size of 49,152 tokens and employs the Byte-Pair Encoding (BPE) algorithm, with SentencePiece normalization and boundary handling.

## References
- Gemma 2: improving open language models at a practical size. CoRR abs/2408.00118. External Links: Link, Document, 2408.00118 Cited by: Table 3.
- Advancing generative AI for portuguese with open decoder gervásio PT. CoRR abs/2402.18766. External Links: Link, Document, 2402.18766 Cited by: Table 3.
- Large language models lack understanding of character composition of words. External Links: 2405.11357, Link Cited by: §3.2.4, §5.3, §5.3.

## **Bibliographical References**
for cross-lingual pre-training, understanding and generation. In _Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)_ , pages 6008–6018, Online. Association for Computational Linguistics. 

- Rabeeh Karimi Mahabadi, James Henderson, and Sebastian Ruder. 2021. Compacter: Efficient lowrank hypercomplex adapter layers. In _Advances in Neural Information Processing Systems_ .

## 10.1 Democratizing Language Technology
This involves exploring advanced techniques such as adapter-based transfer, meta-learning for cross-lingual adaptation, and developing robust interlingua representations that capture universal linguistic properties. Furthermore, addressing the scarcity of data in low-resource languages necessitates sophisticated data augmentation and generation methods.

## References
- PORTULAN ExtraGLUE datasets and models: kick-starting a benchmark for the neural processing of Portuguese. In Workshop on Building and Using Comparable Corpora (BUCC) @ LREC-COLING 2024, P. Zweigenbaum, R. Rapp, and S. Sharoff (Eds.), pp. 24–34. External Links: Link Cited by: §2.
- Broken words, broken performance: effect of tokenization on performance of llms. External Links: 2512.21933, Link Cited by: §3.2.4.

