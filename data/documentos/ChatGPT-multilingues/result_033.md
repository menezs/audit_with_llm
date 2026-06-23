## F.3 Computational Cost Analysis
Table F.12 summarizes the estimated compute costs for training a model (28 layers, hidden size 1,536, maximum sequence length 4,096, batch size 512) on 500 billion tokens using different tokenizers. Our tokenizer requires approximately FLOPs, compared to FLOPs for Qwen3 and FLOPs for Granite, corresponding to compute savings of roughly 30% and 34%, respectively.

## 4.2 Evaluation Results
Reduced fertility directly translates into computational savings. Using the compute estimation heuristics proposed by ali2024tokenizer, we estimate that training a -billion-parameter model (28 layers, hidden size 1,536, maximum sequence length 4,096, batch size 512) on 500 billion tokens with our tokenizer would require approximately FLOPs, compared to FLOPs for Qwen3’s tokenizer—a reduction of approximately 30%.

## J.5 Performance vs. Compute
Even with a limited compute budget for continual pretraining, the Tucano2-qwen-3.7B-Base model outperforms all similarly sized models in our evaluation suite. The continual pretraining FLOPs represent a negligible fraction of the total compute: 0.13% for the 3.7B model, 0.25% for the 1.5B model, and 0.12% for the 0.5B model.

## Key Observations.
Model FLOP Utilization: At 4 nodes, we achieve 165 TFLOPS per A100 GPU, corresponding to approximately 53% of the theoretical peak (312 TFLOPS for BF16 operations). As we scale to 64 nodes, FLOPS per GPU decreases slightly to 144 (46%), reflecting increased communication overhead relative to computation. This is expected behavior. 
- 
•

## J.5 Performance vs. Compute
Table J.40 provides a detailed breakdown of compute costs for all evaluated models, including separate accounting of pretraining (PT) and continual pretraining (CPT) FLOPs. Total compute is estimated as .

## Efficiency and Environmental Impact.
Training Tucano2-0.6B-Base required approximately 1.471022 FLOPs across 195,000 steps, consuming 872.61 kWh of energy and resulting in an estimated carbon footprint of 332.42 kg CO2e (see Section 10). Compared to the original Tucano-2b4 model, which required 11,749 kWh and produced 4,475 kg CO2e, this represents a 92% reduction in both energy consumption and carbon emissions while achieving superior aggregate benchmark performance. Detailed per-benchmark learning curves are provided in Appendix I.6.

## FlashAttention2.
On NVIDIA A100 GPUs, FlashAttention-2 reaches up to 73% of theoretical peak FLOPS for attention operations.

## 3.4 Data Ablation Study
In total, this ablation study involved training 4 separate 1.5 billion-parameter models for a total of 184 billion tokens, which translates to approximately 1.651021 FLOPs of compute. We estimate that the total energy consumed during these experiments was approximately 1,600 kWh, resulting in a carbon footprint of approximately 607 kg CO2e (see Section 10).

## F.3 Computational Cost Analysis
The reduced computational cost of our tokenizer yields substantial computational savings during training. Following the compute-estimation methodology of ali2024tokenizer, we estimate the FLOPs required to train a model under a fixed token budget of 500 billion tokens. The compute cost is approximated as:

| (1) | 

where:

## 10.2 Resource Consumption Beyond Carbon
Training AI models not only consumes energy during computation but also requires substantial material resources for manufacturing the training hardware, in this case, NVIDIA A100 SXM GPUs. Based on the material composition of the GPUs, their assumed operational lifespan, and the model FLOP utilization achieved during training runs, the share of hardware-related resource consumption attributable to each training run can be estimated.

## 3.4 Data Ablation Study
To measure the impact of each data mixture on model performance, we trained separate 1.5-billion-parameter language models on each dataset, using the same architecture and training hyperparameters across all runs. All models were trained on a total of 46 billion tokens, corresponding to a compute budget of approximately 4.141020 FLOPs. For the Edu+Synth mixture, we sampled from both datasets equally during training, ensuring the model saw 23 billion tokens from each subset.

## 4.1 Multilingual Pre-training Datasets
Pre-training is the most time-consuming and resource-intensive stage during a typical MLLMs training.
Compared to alignment data, the amount of pre-training data tends to be much larger. Qwen (Bai et al., 2023a) has undergone pre-training on 2 to 3 trillion tokens, Baichuan 2 (Yang et al., 2023a) on 2.6 trillion tokens, and the LLaMA 3444https://ai.meta.com/blog/meta-llama-3 model on 15 trillion tokens.

## 6.2 Software Framework
- 
• 
Mixed-precision training: BF16 reduces memory footprint and accelerates training without compromising stability. TF32 tensor cores further enhance GEMM throughput on NVIDIA Ampere GPUs (valero2023mixed). 
- 
• 
FlashAttention2: This memory-efficient attention implementation (dao2023flashattention2fasterattentionbetter) reduces memory complexity from to for sequence length , achieving up to 73% of theoretical peak FLOPS on A100 GPUs. 
- 
•

## F.3 Computational Cost Analysis
These reductions compound across multiple training runs, ablation studies, and continual pretraining phases, highlighting the importance of tokenizer efficiency in resource-constrained research scenarios.

## 10.2 Resource Consumption Beyond Carbon
Using the mineral composition analysis reported in falk2025morethancarbon and the FLOP-based resource allocation methodology introduced in falk2025flops, we estimate the aggregated material footprint of all training runs in the Tucano 2 series. This includes all pre-training and post-training runs across all model sizes (see Table 9).

## H.3.2 Scaling Results
Table H.24 presents scaling results across all configurations. We report the time per training step, the achieved tokens per second, the compute utilization (FLOPS per GPU), and the speedup relative to the 4-node baseline.

## 5.3 Pre-training Strategies
The loss curve demonstrates that this strategy achieves significantly better performance compared to the original pre-training strategy. MiniCPM suggests that 10% of training steps dedicated to the decay stage is sufficient.

## **5.6 Pretraining**
We conduct a small-scale pretraining experiment using a Llama-like architecture with 1.5 billion parameters. The experiment is to pretrain on a dataset of 1 billion tokens. We reuse the dataset 

22879

## **5.6 Pretraining**
and codebase developed by Sanyal et al. (2024)[4] . The pretraining corpus is collected from various sources and domains, including arXiv, books, Common Crawl, GitHub, StackExchange, and Wikipedia (Weber et al., 2024). To train the reference model, we use 10% of the data. Table 3 presents the performance of DuoLearn in this pretraining. Generally, DuoLearn successfully mitigates the MIA risk, reducing AUC from 0.9 to 0.55 and TPR at 1% FPR from 0.4 to 0.04, with minimal degradation on the model performance.

## 2.4 Continued Pretraining
Recent frontier models train hundreds of billions of parameters on tens of trillions of tokens. Naturally, such training runs have a high computational cost. In this scenario, continued pretraining emerges as a strategy for improving results with fewer computation resources.

