## 10.4 Towards Efficient and Sustainable MLLMs
Future research should focus on developing more efficient training algorithms, exploring model compression techniques, and investigating hardware acceleration strategies to make MLLMs more accessible and computationally sustainable. This includes exploring lightweight architectures, knowledge distillation methods, and distributed training strategies to reduce computational costs while maintaining performance.

## 10.4 Towards Efficient and Sustainable MLLMs
Research should prioritize developing more efficient training algorithms, including techniques like sparse training, pruning, and quantization, as well as exploring lightweight model architectures and model compression methods such as knowledge distillation. Furthermore, investigating hardware acceleration strategies, including specialized hardware and distributed training, can significantly reduce computational costs.

## 4.2 Evaluation Results
We evaluated our tokenizer alongside several recent multilingual and Portuguese-adapted models on a corpus of 600,000 Portuguese words. Table 1 presents a summary of key results. Our Tucano 2 tokenizer achieves the lowest fertility (1.51) and highest compression efficiency (2.88 characters per token), outperforming all compared tokenizers. Detailed evaluation results on mixed (Portuguese, English, and code) data, as well as compute cost estimates based on fertility values, are provided in Appendix F.

## 2.4 Continued Pretraining
Recent frontier models train hundreds of billions of parameters on tens of trillions of tokens. Naturally, such training runs have a high computational cost. In this scenario, continued pretraining emerges as a strategy for improving results with fewer computation resources.

## Continual pretraining is a compute-efficient path to strong performance.
The entire Tucano-qwen family (three model scales, 50–100B tokens each) was trained for 2,326 kWh, which is only 2.7 the cost of training the 670M Tucano2-0.6B-Base from scratch. Given that the 3.7B Tucano-qwen models surpass substantially larger baselines on Portuguese benchmarks (Section 8), continual pretraining with tokenizer transplantation is a promising, energy-efficient strategy for language adaptation.

## 4 Tokenization
As previously noted in prior work (finardi2021berta; larcher2023cabrita; correa2024teenytinyllama), the efficiency of a tokenization scheme in compressing a given language directly affects the training cost of the corresponding language model. A tokenizer specifically tailored to a target domain can significantly reduce the number of tokens required to encode text (larcher2023cabrita; correa2024teenytinyllama), thereby reducing training time, inference latency, and computational costs.

## Key Observations.
- 
• 
Near-Linear Speedup: Scaling from 4 nodes to 64 nodes (16 increase in hardware) yields a 13.96 speedup, corresponding to 87.3% parallel efficiency. 
- 
• 
Throughput Scaling: Tokens per second increase from 55K (4 nodes) to 775K (64 nodes), enabling efficient training of large models on trillion-token datasets. At the 64-node configuration, the system processes 774K tokens/second, sufficient to complete a 1-trillion-token training run in approximately 15 days of continuous training. 
- 
•

## 10.4 Towards Efficient and Sustainable MLLMs
The computational demands of MLLMs present significant challenges to their widespread accessibility and sustainability. Training and deploying these massive models require substantial resources, raising concerns about their environmental impact and limiting their use by researchers and practitioners with constrained budgets. Addressing this challenge necessitates a multifaceted approach focusing on efficiency improvements across various dimensions.

## Abstract
Abstract. The performance of large language models (LLMs) is deeply influenced by the quality and composition of their training data. While much of the existing work has centered on English, there remains a gap in understanding how to construct effective training corpora for other languages. We explore scalable methods for building web-based corpora for LLMs. We apply them to build a new 120B token corpus in Portuguese that achieves competitive results to an industrial-grade corpus.

## 3.2 Model Training
We trained on TPUs v2-128, which was generously granted to us by Google’s TRC program. We used the seqio and t5x [Roberts et al.,, 2023] frameworks to train and the lm-evaluation-harness framework [Gao et al.,, 2024] to perform our evaluations.

Our training runs started from the TinyLlama checkpoint trained by 1 trillion tokens in English; we use a learning rate of 1e-3 with the Adafactor optimizer [Shazeer and Stern,, 2018], batch size of 256, and sequence length of 4096 tokens using packing.

## 2.1 Language Specialization
Tucano Corrêa et al., [2024] introduces models with up to 2.4 billion parameters, leveraging Gigaverbo, a mixture of datasets refined using custom classifiers. This work presents Curió 1.1B, a model trained on 120 billion unique tokens. Curió operates at a scale comparable to Tucano but is initialized from TinyLlama 1T [Zhang et al.,, 2024] rather than being trained from scratch.

## F.3 Computational Cost Analysis
These reductions compound across multiple training runs, ablation studies, and continual pretraining phases, highlighting the importance of tokenizer efficiency in resource-constrained research scenarios.

## Key Observations.
- 
• 
On individual Easy Set evaluations (Table I.33), Tucano2-0.6B-Base achieves best-in-class performance on ARC Challenge, Calame, and Global PIQA, highlighting strengths in science reasoning, Portuguese language modeling, and physical commonsense. 
- •
- 
• 
Despite using significantly less compute than Curió-1.1B (which trained on 1 trillion tokens of pretraining and 150 billion tokens of continual pretraining), Tucano2-0.6B-Base achieves comparable overall performance.

## F.3 Computational Cost Analysis
The reduced computational cost of our tokenizer yields substantial computational savings during training. Following the compute-estimation methodology of ali2024tokenizer, we estimate the FLOPs required to train a model under a fixed token budget of 500 billion tokens. The compute cost is approximated as:

| (1) | 

where:

## 3.2 Model Training
In this work, we explore the impacts of numerous steps in creating a large dataset for continued LLM training. To study these impacts, we chose to train a TinyLlama model trained in 1 trillion tokens in English999https://huggingface.co/TinyLlama/TinyLlama-1.1B-intermediate-step-480k-1T. We selected this model for the following reasons:

## 3.4 Data Ablation Study
Even with a much smaller compute budget (46B tokens) compared to other models (e.g., Curió seen 1 trillion tokens of pretraining and 150 billion tokens of continual pretraining, Llama-3.2-1B seen 9 trillion tokens of pretraining), the models trained on GigaVerbo-v2 and GigaVerbo-v2 Synth achieve competitive performance across all evaluated benchmarks (see Appendix E).

## 4.4 Training from Scratch x Continued Pretraining
Figure 6 illustrates the NPM during our from-scratch training. The gains are generally increasing but show high variance. Notably, around the 200 billion tokens mark, approaching the end of the two epochs, some checkpoints demonstrate performance comparable to Tucano 1.1B, a recent Portuguese LLM trained from scratch on 250 billion tokens using the Gigaverbo dataset.

## **Abstract**
As a result, they either require significant computational resources or fail to effectively mitigate privacy risks in LLMs. In this work, we propose DuoLearn, a lightweight yet effective empirical privacy defense for protecting training data of language models by leveraging token-specific characteristics. By analyzing token dynamics during training, we propose a token selection strategy that categorizes tokens into hard tokens for learning and memorized tokens for unlearning.

## 7.1 Multilingual Tokenizer Evaluation
The extrinsic evaluation evaluates the impact of the tokenizer on the performance of LLMs, with respect to downstream tasks performance and computational costs.

The research found that tokenizers trained with a balanced share across languages achieve better fertility and parity scores. The impact of worst, higher fertility will increase computational costs.

## 4.1 Multilingual Pre-training Datasets
Pre-training is the most time-consuming and resource-intensive stage during a typical MLLMs training.
Compared to alignment data, the amount of pre-training data tends to be much larger. Qwen (Bai et al., 2023a) has undergone pre-training on 2 to 3 trillion tokens, Baichuan 2 (Yang et al., 2023a) on 2.6 trillion tokens, and the LLaMA 3444https://ai.meta.com/blog/meta-llama-3 model on 15 trillion tokens.

