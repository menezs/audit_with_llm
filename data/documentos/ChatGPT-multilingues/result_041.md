## Continual pretraining is a compute-efficient path to strong performance.
The entire Tucano-qwen family (three model scales, 50–100B tokens each) was trained for 2,326 kWh, which is only 2.7 the cost of training the 670M Tucano2-0.6B-Base from scratch. Given that the 3.7B Tucano-qwen models surpass substantially larger baselines on Portuguese benchmarks (Section 8), continual pretraining with tokenizer transplantation is a promising, energy-efficient strategy for language adaptation.

## 2.4 Continued Pretraining
Recent frontier models train hundreds of billions of parameters on tens of trillions of tokens. Naturally, such training runs have a high computational cost. In this scenario, continued pretraining emerges as a strategy for improving results with fewer computation resources.

## 2 Related Work
Large Language Models (LLMs) have demonstrated impressive capabilities, primarily due to extensive training on high-resource language data, leading to a performance disparity in low-resource languages (LRLs). To address this, various adaptation strategies have been explored, including continued pre-training on limited, authentic, or synthetically generated LRL corpora Joshi et al. (2024).

## 3.2 Model Training
- 
•
TinyLlama is a small model with 1.1B parameters, allowing us to perform multiple training runs with more than 100 billion tokens each. 
- 
•
It utilizes a recent model architecture in Llama2 [Touvron et al.,, 2023]. 
- 
•
We have complete information on the type of data TinyLlama was trained on, which allows us to better discuss the results. 
- 
•

## F.3 Computational Cost Analysis
The reduced computational cost of our tokenizer yields substantial computational savings during training. Following the compute-estimation methodology of ali2024tokenizer, we estimate the FLOPs required to train a model under a fixed token budget of 500 billion tokens. The compute cost is approximated as:

| (1) | 

where:

## Abstract
Abstract. The performance of large language models (LLMs) is deeply influenced by the quality and composition of their training data. While much of the existing work has centered on English, there remains a gap in understanding how to construct effective training corpora for other languages. We explore scalable methods for building web-based corpora for LLMs. We apply them to build a new 120B token corpus in Portuguese that achieves competitive results to an industrial-grade corpus.

## 4.4 Training from Scratch x Continued Pretraining
Our model, trained from scratch on 120 billion Portuguese tokens, achieves an NPM of 11.7. Doubling the training size by performing an additional epoch on the ClassiCC-PT dataset yields an extra 3.2 NPM points, bringing the total to 14.9. This score is comparable to that achieved by Tucano 1.1B [Corrêa et al.,, 2024], which is expected, as both models were trained on a similar number of Portuguese tokens, although using different datasets.

## 10.4 Towards Efficient and Sustainable MLLMs
Future research should focus on developing more efficient training algorithms, exploring model compression techniques, and investigating hardware acceleration strategies to make MLLMs more accessible and computationally sustainable. This includes exploring lightweight architectures, knowledge distillation methods, and distributed training strategies to reduce computational costs while maintaining performance.

## J.3 Data Mixture
The 1.5B model benefits from a larger training budget (100B tokens), enabling inclusion of lower-threshold web data (education score 3) and additional repetition of high-quality subsets. For the 0.5B and 3.7B models, the data budget was limited to 50B tokens due to project timeline and compute constraints.

## 4.4 Training from Scratch x Continued Pretraining
Figure 6 illustrates the NPM during our from-scratch training. The gains are generally increasing but show high variance. Notably, around the 200 billion tokens mark, approaching the end of the two epochs, some checkpoints demonstrate performance comparable to Tucano 1.1B, a recent Portuguese LLM trained from scratch on 250 billion tokens using the Gigaverbo dataset.

## **5.1 Experiment Settings**
**Implementation** . We conduct full fine-tuning for GPT-2 and Pythia. For computing efficiency, Llama-2 fine-tuning is implemented using LowRank Adaptation (LoRA) (Hu et al., 2022a) which leads to ~4.2M trainable parameters. Additionally, we use subsets of 3K samples to fine-tune the LLMs. The data used to train DuoLearn’s reference model is disjoint from either the target model’s or the reference attack model’s training data. We present additional implementation details in Appendix C.1. 

22876

## 3.1 Dense Transformer
Following the subsequent success of GPT models (Brown et al., 2020a; Ouyang et al., 2022a), the preferred approach shifted to the decoder-only model, which excel in generation tasks. Useful pre-training of these models involves training with a substantial number of parameters, say over 7 billion, on a massive amount of tokens, over 1 trillion. This process requires extensive GPU memory and time, which represents a significant cost.

## 1 Introduction
Given the high computational cost of training LLMs from scratch, our approach in this work emphasizes continual pretraining from open-weight models. We study how different data selection methods and preprocessing strategies influence performance when transitioning a model extensively trained in English [Zhang et al.,, 2024] to a new language like Portuguese. This setup enables us to evaluate the effects of data quality on model adaptation [Gogoulou et al.,, 2024].

Our main contributions are as follows:

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
O documento indica que o LLM foi treinado com estratégias de modelação de linguagem e ajuste de instruções. **“Um desafio fundamental no desenvolvimento deste modelo foi a falta de ‘benchmarks’ [referências] para monitorizar o progresso do desempenho do modelo”**, é apontado no relatório.

## 3.2 Model Training
In this work, we explore the impacts of numerous steps in creating a large dataset for continued LLM training. To study these impacts, we chose to train a TinyLlama model trained in 1 trillion tokens in English999https://huggingface.co/TinyLlama/TinyLlama-1.1B-intermediate-step-480k-1T. We selected this model for the following reasons:

## 3.4 Data Ablation Study
Even with a much smaller compute budget (46B tokens) compared to other models (e.g., Curió seen 1 trillion tokens of pretraining and 150 billion tokens of continual pretraining, Llama-3.2-1B seen 9 trillion tokens of pretraining), the models trained on GigaVerbo-v2 and GigaVerbo-v2 Synth achieve competitive performance across all evaluated benchmarks (see Appendix E).

## 5.2 Signal Analysis
Our analysis reveals substantial challenges with the existing suite. For SmolLM3-3b, certain benchmarks require 755B–1T+ tokens before surpassing their baselines by 5% (Table G.14). Meanwhile, benchmarks like ASSIN2 RTE, FAQUAD NLI, HateBR, and TweetSentBR exhibit extremely high volatility. Only ENEM, BLUEX, and OAB exhibit reasonable signal-to-noise ratios ( 4) and strong Spearman correlations ( 0.8), but these still require substantial training budgets before yielding meaningful signals.

## 4.1 Multilingual Pre-training Datasets
Pre-training is the most time-consuming and resource-intensive stage during a typical MLLMs training.
Compared to alignment data, the amount of pre-training data tends to be much larger. Qwen (Bai et al., 2023a) has undergone pre-training on 2 to 3 trillion tokens, Baichuan 2 (Yang et al., 2023a) on 2.6 trillion tokens, and the LLaMA 3444https://ai.meta.com/blog/meta-llama-3 model on 15 trillion tokens.

## 5.2 Signal Analysis
To quantify benchmark reliability, we evaluate SmolLM3-3b (bakouch2025smollm3), a 3-billion-parameter multilingual model trained on 11.5 trillion tokens—including Portuguese, albeit in a smaller and more diluted proportion—across multiple checkpoints from its training run. Following penedo2025fineweb2pipelinescale, we define three signal-quality metrics:

## 8.1 Motivation
However, the Qwen3 series employs a vocabulary of 151K tokens—approximately three times that of our Portuguese-optimized tokenizer (Section 4). This large, multilingual vocabulary introduces significant inefficiencies for Portuguese-focused tasks: many tokens are irrelevant to Portuguese, inflating memory consumption during training and reducing inference throughput.

