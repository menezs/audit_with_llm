## 8.1 Motivation
However, the Qwen3 series employs a vocabulary of 151K tokens—approximately three times that of our Portuguese-optimized tokenizer (Section 4). This large, multilingual vocabulary introduces significant inefficiencies for Portuguese-focused tasks: many tokens are irrelevant to Portuguese, inflating memory consumption during training and reducing inference throughput.

## 4.2 Evaluation Results
We evaluated our tokenizer alongside several recent multilingual and Portuguese-adapted models on a corpus of 600,000 Portuguese words. Table 1 presents a summary of key results. Our Tucano 2 tokenizer achieves the lowest fertility (1.51) and highest compression efficiency (2.88 characters per token), outperforming all compared tokenizers. Detailed evaluation results on mixed (Portuguese, English, and code) data, as well as compute cost estimates based on fertility values, are provided in Appendix F.

## 1 Overview
Multilingual models still exhibit large performance gaps across underrepresented languages (virtanen2019multilingualenoughbertfinnish; Martin_2020; armengolestape2021multilingualmodelsbestchoice; Corr_a_2025), and reliance on closed, compute-intensive foundations limits adoption in resource-poor settings. It is worth further stressing the (un)reproducibility aspect.

## 11 Conclusion
Our pretraining and continual pretraining strategies demonstrate that carefully curated, language-specific data pipelines and efficient tokenization can yield models that outperform or match multilingual baselines. In particular, Tucano2-qwen-3.7B-Instruct achieves the highest Knowledge & Reasoning score among all models in the 3–4B parameter range, while Tucano2-qwen-3.7B-Think produces chain-of-thought reasoning entirely in Portuguese, a capability largely absent from prior open Portuguese models.

## 7.6 Toward Continual Pretraining
To bridge this capability gap, continual pretraining—adapting larger multilingual base models to Portuguese using our curated datasets—represents a promising direction for future work. This approach has been extensively explored in the Portuguese NLP literature (Pires_2023; almeida2024sabia2newgenerationportuguese; almeida2025buildinghighqualitydatasetsportuguese), though with varying degrees of success.

## 10.1 Democratizing Language Technology
Democratizing language technology and effectively addressing linguistic diversity represent paramount challenges in MLLM research. Current models often exhibit a significant performance disparity, favoring high-resource languages like English due to data abundance. Bridging this gap requires innovative approaches to cross-lingual transfer learning, enabling efficient knowledge transfer from resource-rich to resource-scarce languages.

## F.2 Evaluation on Mixed-Language Text
To assess tokenizer performance on our intended pretraining mixture, we evaluated all tokenizers on a mixed corpus of 600,000 words comprising Portuguese, English, and code snippets in proportions representative of our training data. Results are presented in Table F.11.

## 4 Tokenization
Building on our previous experience with Portuguese-only tokenizers, we extended our focus to include a multilingual mixture of Portuguese, English, and code. This decision was motivated by our training mixture, which incorporates high-quality English and code data alongside Portuguese content (see Section 7). An efficient tokenizer that handles all three domains enables us to leverage these resources without introducing data outside our tokenizer’s domain.

## References
- PORTULAN ExtraGLUE datasets and models: kick-starting a benchmark for the neural processing of Portuguese. In Workshop on Building and Using Comparable Corpora (BUCC) @ LREC-COLING 2024, P. Zweigenbaum, R. Rapp, and S. Sharoff (Eds.), pp. 24–34. External Links: Link Cited by: §2.
- Broken words, broken performance: effect of tokenization on performance of llms. External Links: 2512.21933, Link Cited by: §3.2.4.

## European Portuguese Benchmarks.
While translation enables rapid expansion of benchmarks across languages, many linguistic phenomena do not transfer cleanly, potentially compromising evaluation validity. This limitation has motivated the creation of resources designed natively in Portuguese. ALBA addresses this challenge by covering multiple linguistic dimensions and being developed entirely in pt-PT from the outset.

## Appendix F Tokenization: Details
This section provides detailed evaluation results for our tokenizer across multiple configurations, including comparisons with contemporary multilingual and Portuguese-adapted models.

## 2 Related Work
In some cases, multilinguality can even pose a "curse" where LRL performance is hindered due to disproportionate resource allocation to high-resource languages Chang et al. (2024). To counteract these limitations and facilitate more effective knowledge generalization, methods like cross-lingual optimization have been proposed to enhance language transfer from high-resource to low-resource settings Lee et al. (2025).

## 5.2 Overall Results
Overall, fully open models achieve lower scores. OLMo-2 performs poorly due to its monolingual (English-only) training. Multilingual models such as Euro-LLM and Apertus-8B perform better, but still lag behind the strongest open-weight models. AMALIA, tailored for European Portuguese (pt-PT), achieves the strongest results among fully open models, even outperforming the larger Gemma 3-12B in culturally bound semantics and lexicology, highlighting the benefits of language-specific specialization.

## Abstract
Multilingual large language models (LLMs) often demonstrate a performance gap between English and non-English languages, particularly in low-resource settings. Aligning these models to low-resource languages is essential yet challenging due to limited high-quality data. While English alignment datasets are readily available, curating equivalent data in other languages is expensive and time-consuming.

## **Acknowledgements**
We also make available baseline models for 10 of these tasks, developed with the low-rank adaptation approach over a state-of-theart and open language model for Portuguese. 

Even though MT datasets have their limitations and pitfalls, our manual analysis has found a relatively reduced amount of (translation and label) errors. We believe this renders our obtained datasets highly useful for assessing the comparative performance of neural language models for Portuguese.

## Abstract
As Large Language Models (LLMs) expand across multilingual domains, evaluating their performance in under-represented languages becomes increasingly important. European Portuguese (pt-PT) is particularly affected, as existing training data and benchmarks are mainly in Brazilian Portuguese (pt-BR).

## 4.2 Evaluation Results
To assess tokenizer quality, we employ two standard metrics (rust2021goodtokenizermonolingualperformance):

- 
• 
Subword Fertility (SF): The average number of tokens per word. Lower values indicate more efficient encoding, with a theoretical minimum of 1.0 (each word is a single token). 
- 
• 
Proportion of Continued Words (PCW): The ratio of words encoded with two or more tokens. Lower values indicate less aggressive word splitting.

## **4. PORTULAN ExtraGLUE**
In fact, the inner workings of MT and the differences between languages (in our case, English and Portuguese) may impact the validity of the gold labels in supervised tasks. This is something we analyze in this section before providing details on the PORTULAN ExtraGLUE datasets we obtained. 

For MT, we use DeepL[4] , a commercial MT tool that tailors translation to two Portuguese variants, European (pt-PT) and Brazilian (pt-BR).

## Abstract
Abstract. The performance of large language models (LLMs) is deeply influenced by the quality and composition of their training data. While much of the existing work has centered on English, there remains a gap in understanding how to construct effective training corpora for other languages. We explore scalable methods for building web-based corpora for LLMs. We apply them to build a new 120B token corpus in Portuguese that achieves competitive results to an industrial-grade corpus.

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

