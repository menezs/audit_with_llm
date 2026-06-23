## Abstract
We show that adapting a model to the target language leads to performance improvements, reinforcing the importance of high-quality, language-specific data. While our case study focuses on Portuguese, our methods are applicable to other languages, offering insights for multilingual LLM development.

## 7.6 Toward Continual Pretraining
To bridge this capability gap, continual pretraining—adapting larger multilingual base models to Portuguese using our curated datasets—represents a promising direction for future work. This approach has been extensively explored in the Portuguese NLP literature (Pires_2023; almeida2024sabia2newgenerationportuguese; almeida2025buildinghighqualitydatasetsportuguese), though with varying degrees of success.

## 5.1 Baseline Language Models
We evaluate multilingual instruction-tuned LLMs with 7B–12B parameters, including fully open-source and open-weight models from major families (e.g., OLMo, Mistral, Gemma, Qwen, and LLaMA). Models were selected based on strong reported Portuguese and multilingual performance, public availability, and architectural diversity, while controlling for model scale to enable fair comparison.

## 4.4 Training from Scratch x Continued Pretraining
Regarding continued pretraining, Curió 1.1B, which starts from TinyLlama 1T, displays a significant advantage and achieves an impressive NPM of 27.1. This result suggests that leveraging existing models, even those trained primarily on English data, provides a stronger foundation for continued training in Portuguese than starting from scratch, even when using twice as many in-language tokens.

## 2.1 Language Specialization
Several recent studies have focused on developing specialized language models for Portuguese at varying scales [Souza et al.,, 2020; Santos et al.,, 2024; Rodrigues et al.,, 2023; Lopes et al.,, 2024]. The Sabia models (7B and 65B) are based on Llama 7B and 65B, respectively, and are further trained on 10 billion tokens from ClueWeb-A, resulting in substantial performance gains.

## 11 Conclusion
Our pretraining and continual pretraining strategies demonstrate that carefully curated, language-specific data pipelines and efficient tokenization can yield models that outperform or match multilingual baselines. In particular, Tucano2-qwen-3.7B-Instruct achieves the highest Knowledge & Reasoning score among all models in the 3–4B parameter range, while Tucano2-qwen-3.7B-Think produces chain-of-thought reasoning entirely in Portuguese, a capability largely absent from prior open Portuguese models.

## 6 Multilingual Tuning
We will also discuss specific tuning methods used to enhance particular multilingual capabilities.

## 1 Introduction
We show that substantial performance gains can be achieved through continual pretraining in a new language (Portuguese), even when starting from a base model originally trained exclusively in another language (English).

## 6.1 Basic Tuning Strategies
Here we introduce foundational tuning techniques for adapting the general capabilities of MLLMs to specific objectives. These techniques also serve as the basis for multilingual tuning. They are: instruction tuning, preference tuning, and continual pre-training.

## 8.1 Motivation
Continual pretraining offers a pragmatic alternative: by adapting strong multilingual base models to the target domain, one can leverage the rich representations already learned during large-scale pretraining while focusing adaptation effort on Portuguese (ke2023continualpretraininglanguagemodels).

## **1. Introduction**
As a way of their practical validation, for most tasks, we include experimental evaluation of different Portuguese language models fine-tuned with the respective datasets. Hence, for many of them, these will be the first models to address that task in Portuguese, and we thus contribute the first baselines for them. To that end, we resort to the encoder Albertina language model (Rodrigues et al., 2023) and the low-rank adaptation approach (Hu et al., 2022).

## 2.1 Language Specialization
While most LLM development has focused on English, due to its abundant resources and research attention, several studies have shown that specializing models in a target language can yield substantial performance gains, particularly on benchmarks in that language [Gogoulou et al.,, 2024; Almeida et al.,, 2024; Abonizio et al.,, 2024; Pipatanakul et al.,, 2023; Bai et al.,, 2023; Martins et al.,, 2024; Nguyen et al.,, 2023].

## 1 Overview
Our models achieve strong gains over prior open Portuguese baselines and outperform similarly sized multilingual models across multiple Portuguese benchmarks. Finally, we release a comprehensive evaluation harness for Portuguese that supports assessment at both early and late training stages, including long-context settings.

In summary, our main contributions are:

## 6.4.1 Adaptation to New Languages
Although the techniques employed for adaptation to new languages are general, primarily focusing on vocabulary expansion and continual pre-training, the target languages for adaptation vary across different works (Cui et al., 2023c; Kim et al., 2024a; Fujii et al., 2024; Lin et al., 2024; Nguyen et al., 2023a).

## 8 Interpretability
Training an MLLM with multilingual data and subsequently fine-tuning it with multilingual instruction data can result in a highly effective MLLM. However, understanding the underlying mechanisms of such a model becomes challenging due to the diverse distribution of the training data and the complexity of the model’s structure. Exploring the interpretability of MLLMs, or just MLLMs in general, is crucial for several reasons.

## 2.1 Language Specialization
A parallel line of research has explored language specialization, that is, adapting or training models to excel in a particular language rather than a topical domain.

## 3 Architectures
As large language models can excel in English, their performance varies though across the other languages. Accordingly, there is a growing need to advance multilingual large language models in order to ensure a balanced performance across a broader range of languages. Against this context, the goal of the present section is to provide a thorough examination of both LLMs and MLLMs.

## 5 Conclusions
Lastly, we demonstrated the importance of localized data. Both Curió-1.1B and TinyLlama 2T started from the same base model (TinyLlama 1T), but followed different training paths: Curió-1.1B was further pretrained on 100 billion Portuguese tokens, while TinyLlama 2T continued training on 1 trillion English tokens. Curió-1.1B achieved significantly better results on Portuguese tasks, highlighting the value of language-specific pretraining.

## **Acknowledgements**
We also make available baseline models for 10 of these tasks, developed with the low-rank adaptation approach over a state-of-theart and open language model for Portuguese. 

Even though MT datasets have their limitations and pitfalls, our manual analysis has found a relatively reduced amount of (translation and label) errors. We believe this renders our obtained datasets highly useful for assessing the comparative performance of neural language models for Portuguese.

## 1 Overview
In prior work, we sought to “seed the soil” for Portuguese NLP by providing foundational resources and models in an open-source fashion. In correa2024teenytinyllama, we explored whether monolingual models could outperform multilingual ones when trained to the level recommended by the Chinchilla scaling laws (hoffmann2022training) as compute-optimal.

