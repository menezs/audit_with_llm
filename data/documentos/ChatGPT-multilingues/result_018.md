## 8.2 Tokenizer Transplantation (OMP)
Using the mergekit-tokensurgeon utility (goddard2025arceesmergekittoolkitmerging), we transplant our 49K-token Portuguese-optimized tokenizer into three Qwen3 base models (0.6B, 1.7B, 4B). The vocabulary reduction from 151K to 49K removes approximately 68% of embedding parameters, yielding the Tucano2-qwen models: Tucano2-qwen-0.5B-Base (from Qwen3-0.6B-Base), Tucano2-qwen-1.5B-Base (from Qwen3-1.7B-Base), and Tucano2-qwen-3.7B-Base (from Qwen3-4B-Base).

## J.1 Tokenizer Transplantation: Initial Results
Easy Set degradation is concentrated in token-prediction-sensitive tasks (CALAME, LAMBADA), consistent with the expected impact of vocabulary replacement on next-token prediction distributions.

## 8.1 Motivation
We address this challenge by transplanting the tokenizer, replacing the Qwen3 vocabulary with our more efficient tokenizer while preserving the pretrained weights.

## 2 Taxonomy and Roadmap
Finally, it addresses specialized tuning techniques for the enhancement of specific multilingual capabilities.

## 6 Multilingual Tuning
We will also discuss specific tuning methods used to enhance particular multilingual capabilities.

## 4 Tokenization
As previously noted in prior work (finardi2021berta; larcher2023cabrita; correa2024teenytinyllama), the efficiency of a tokenization scheme in compressing a given language directly affects the training cost of the corresponding language model. A tokenizer specifically tailored to a target domain can significantly reduce the number of tokens required to encode text (larcher2023cabrita; correa2024teenytinyllama), thereby reducing training time, inference latency, and computational costs.

## F.3 Computational Cost Analysis
The term represents the cost of the input embedding and output (unembedding) projection to the vocabulary, which is amortised across layers and scales with the vocabulary size .

## F.3 Computational Cost Analysis
These reductions compound across multiple training runs, ablation studies, and continual pretraining phases, highlighting the importance of tokenizer efficiency in resource-constrained research scenarios.

## F.1 Evaluations on Portuguese-Only Text
Table F.10 presents tokenization metrics on a corpus of 600,000 Portuguese words.

## 5.3 Results Analysis
This contrast in performance may be attributed to the way LLMs process natural language, specifically the segmentation of words into tokens. Although tokenization can enhance performance on tasks involving syntax and grammatical structures Choudhary et al. (2025); Waldis et al. (2024); Warstadt et al. (2023), it can adversely affect others, such as word insertion and retrieval, as well as character counting, insertion, and deletion Shin and Kaneko (2024).

## 8.1 Motivation
However, the Qwen3 series employs a vocabulary of 151K tokens—approximately three times that of our Portuguese-optimized tokenizer (Section 4). This large, multilingual vocabulary introduces significant inefficiencies for Portuguese-focused tasks: many tokens are irrelevant to Portuguese, inflating memory consumption during training and reducing inference throughput.

## References
- PORTULAN ExtraGLUE datasets and models: kick-starting a benchmark for the neural processing of Portuguese. In Workshop on Building and Using Comparable Corpora (BUCC) @ LREC-COLING 2024, P. Zweigenbaum, R. Rapp, and S. Sharoff (Eds.), pp. 24–34. External Links: Link Cited by: §2.
- Broken words, broken performance: effect of tokenization on performance of llms. External Links: 2512.21933, Link Cited by: §3.2.4.

## **B.4 Emerging African Initiatives and Challenges**
It calls for a reevaluation of strategies aimed at improving language representation in AI.

## 2.4 Continued Pretraining
This approach has gained popularity, being employed in specializing models in code [Roziere et al.,, 2023], medicine [Labrak et al.,, 2024; Chen et al.,, 2023] and law [Colombo et al.,, 2024; Wu et al.,, 2023].

Such specialization also occurs at language level. In special in the Portuguese context, Sabiá [Pires et al.,, 2023] showed that is possible to have considerable gains with a fraction of the computational resources using such strategy.

## **DuoLearn with out-of-domain reference models.**
reduce membership inference risks while slightly improving the language modeling performance. The token selection serves as a regularizer that helps to improve the language modeling performance. Additionally, tokens that are learned well in previous epochs may not be selected in the next epochs. This slightly helps to not amplify the memorization on these tokens over epochs. 

**==> picture [137 x 105] intentionally omitted <==**

## 6.4.1 Adaptation to New Languages
For instance, Cui et al. (2023c) aimed to extend English-based LLMs to Chinese. To enhance the efficiency of MLLMs in encoding and decoding Chinese text, they trained an additional tokenizer on Chinese corpora before conducting continual pre-training, expanding the original vocabulary of MLLMs.

## 11 Conclusion
Our pretraining and continual pretraining strategies demonstrate that carefully curated, language-specific data pipelines and efficient tokenization can yield models that outperform or match multilingual baselines. In particular, Tucano2-qwen-3.7B-Instruct achieves the highest Knowledge & Reasoning score among all models in the 3–4B parameter range, while Tucano2-qwen-3.7B-Think produces chain-of-thought reasoning entirely in Portuguese, a capability largely absent from prior open Portuguese models.

## 10.4 Towards Efficient and Sustainable MLLMs
Research should prioritize developing more efficient training algorithms, including techniques like sparse training, pruning, and quantization, as well as exploring lightweight model architectures and model compression methods such as knowledge distillation. Furthermore, investigating hardware acceleration strategies, including specialized hardware and distributed training, can significantly reduce computational costs.

## 4.2 Evaluation Results
These efficiency gains compound across pretraining, fine-tuning, and inference, making our tokenizer a cost-effective option for Portuguese language modeling.

## 4.2 Evaluation Results
We evaluated our tokenizer alongside several recent multilingual and Portuguese-adapted models on a corpus of 600,000 Portuguese words. Table 1 presents a summary of key results. Our Tucano 2 tokenizer achieves the lowest fertility (1.51) and highest compression efficiency (2.88 characters per token), outperforming all compared tokenizers. Detailed evaluation results on mixed (Portuguese, English, and code) data, as well as compute cost estimates based on fertility values, are provided in Appendix F.

