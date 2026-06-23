## 6.2 Software Framework
For all models below the 3-billion-parameter threshold, we use DDP; for our 3.7-billion-parameter model, we employ FSDP.

We integrate several performance optimizations into our stack:

## 6.2 Software Framework
Our software stack is built on PyTorch (paszke2019pytorch) and Hugging Face Transformers (wolf-etal-2020-transformers), ensuring compatibility with the broader open-source ecosystem. We employ two parallelism strategies depending on model size, Distributed Data Parallelism (DDP) li2020pytorchdistributedexperiencesaccelerating and Fully Sharded Data Parallelism (FSDP) (zhao2023pytorchfsdpexperiencesscaling).

## 6.2 Software Framework
Comprehensive details on our codebase, library integrations, distributed training strategies (DDP and FSDP), and performance-optimization implementations are provided in Appendix H.2.

## H.2 Software Stack: the Foundry
- 
• 
PyTorch (paszke2019pytorch): Provides a flexible and performant foundation for distributed training, with native support for Distributed Data Parallelism (DDP), Fully Sharded Data Parallelism (FSDP), and mixed-precision training. 
- 
• 
Hugging Face Transformers (wolf-etal-2020-transformers): Ensures compatibility with the broader ecosystem of pre-trained models, serving also as a standardized way to define and port known architectures. 
- 
•

## **2 Related Work**
Similarly these techniques have also been used, even a bit earlier, for text summarization (Farahani et al., 2021).

## FlashAttention2.
We integrate FlashAttention2 (dao2023flashattention2fasterattentionbetter), a highly optimized attention kernel that fuses attention operations and exploits GPU memory hierarchy to achieve IO-optimal complexity. Unlike standard attention implementations that scale quadratically in memory ( for sequence length ), FlashAttention-2 achieves linear memory complexity () through block-wise computation and on-chip SRAM tiling.

## Fully Sharded Data Parallelism (FSDP).
FSDP (zhao2023pytorchfsdpexperiencesscaling) implements the ZeRO optimization strategy (rajbhandari2020zeromemoryoptimizationstraining), sharding optimizer states, gradients, and model parameters across the data-parallel dimension. This enables training models that exceed a single GPU’s memory capacity. During the forward pass, FSDP materializes only the parameter shards required for the current layer (via AllGather), while during the backward pass, gradients are reduced and scattered (via ReduceScatter).

## L.5 Training Configurations
| Training Configuration | 0.5B | 1.5B | 3.7B | 
| Parallelism Strategy | DDP | DDP | FSDP2 (ZeRO-2) | 
| Activation Checkpointing | False | True | True | 
| Total Batch Size | 524,288 tokens | 524,288 tokens | 524,288 tokens | 
| Micro Batch Size | 4 / 4 samples | 4 / 4 samples | 4 / 1 samples | 
| Accumulation Steps | 4 / 4 | 4 / 4 | 4 / 32 | 
| Context Length | 4,096 tokens | 4,096 tokens | 4,096 tokens | 
| Training Steps | 68,635 / 1,115 | 68,635 / 1,115 | 68,635 / 1,115 |

## 6.2 Software Framework
- 
• 
Mixed-precision training: BF16 reduces memory footprint and accelerates training without compromising stability. TF32 tensor cores further enhance GEMM throughput on NVIDIA Ampere GPUs (valero2023mixed). 
- 
• 
FlashAttention2: This memory-efficient attention implementation (dao2023flashattention2fasterattentionbetter) reduces memory complexity from to for sequence length , achieving up to 73% of theoretical peak FLOPS on A100 GPUs. 
- 
•

## J.2 Hyperparameter Settings
| Training Configuration | 0.5B | 1.5B | 3.7B | 
| Parallelism Strategy | DDP | DDP | FSDP2 (ZeRO-2) | 
| Activation Checkpointing | False | False | True | 
| Total Batch Size | 1,048,576 tokens | 1,048,576 tokens | 1,048,576 tokens | 
| Micro Batch Size | 8 samples | 4 samples | 16 samples | 
| Accumulation Steps | 4 | 8 | 2 | 
| Context Length | 4,096 tokens | 4,096 tokens | 4,096 tokens | 
| Training Steps | 50,000 | 100,000 | 50,000 |

## 6.1.2 Preference Tuning
Consequently, the training objective of DPO can be derived from Eq. 5 by minimizing the following objective:

| (6) | 

Apart from RLHF and DPO, there has been a surge of preference tuning approaches proposed in recent years, including IPO (Azar et al., 2024), PRO (Song et al., 2024), RRHF (Yuan et al., 2023b), KTO (Ethayarajh et al., 2024), and SLiC-HF (Zhao et al., 2023), among others (Wu et al., 2024b; Meng et al., 2024; Xiong et al., 2024).

## Distributed Data Parallelism (DDP).
DDP replicates the full model and optimizer state across GPUs and distributes training data across devices. During the backward pass, gradients are averaged across all GPUs using NCCL’s AllReduce collective operation. DDP achieves near-linear scaling efficiency for models that fit comfortably within a single GPU’s memory budget. We use DDP for our smaller models (0.5B–1.5B parameters) when training with modest batch sizes on a small number of nodes.

## L.5 Training Configurations
| Training Configuration | 0.5B | 1.5B | 3.7B | 
| Parallelism Strategy | DDP | DDP | FSDP2 (ZeRO-2) | 
| Activation Checkpointing | False | True | True | 
| Total Batch Size | 524,288 tokens | 524,288 tokens | 524,288 tokens | 
| Micro Batch Size | 4 / 4 samples | 4 / 4 samples | 4 / 1 samples | 
| Accumulation Steps | 4 / 4 | 4 / 4 | 4 / 32 | 
| Context Length | 4,096 tokens | 4,096 tokens | 4,096 tokens | 
| Training Steps | 3,060 / 535 | 3,060 / 535 | 3,060 / 535 | 
| Learning Rate Schedule | |||

## **C.1 Implementation details**
_•_ **DPSGD** . DPSGD is implemented by FastDP (Bu et al., 2023a). We implement DPSGD with fastDP (Bu et al., 2023a) which offers state-ofthe-art efficiency in terms of memory and training speed. We also use automatic clipping (Bu et al., 2023c) and a mixed optimization strategy (Bu et al., 

22884 

**==> picture [455 x 340] intentionally omitted <==**

## Key Observations.
| Component | Version/Configuration | 
| Software Versions | |
| PyTorch | 2.8.0 | 
| CUDA | 12.6.0 | 
| NCCL | 2.18.3 | 
| Transformers | 4.53.2 | 
| Flash-Attention | 2.8.2 | 
| Liger Kernel | 0.6.1 | 
| FSDP Configuration | |
| Sharding Strategy | FULL_SHARD (ZeRO Stage 3) | 
| Mixed Precision Policy | BF16+FP32/TF32 | 
| CPU Offload | Disabled (all states kept on GPU) | 
| Activation Checkpointing | Enabled | 
| NCCL Configuration | |
| Transport | InfiniBand (multi-node) / NVLink (intra-node) |

## Key Observations.
Communication Overhead: The gradual decrease in parallel efficiency from 98.8% (8 nodes) to 87.3% (64 nodes) indicates increasing communication costs as we scale. FSDP’s AllGather and ReduceScatter collectives dominate communication volume, and their relative cost increases as per-GPU computation decreases.

## E.1 Model Architecture and Training Configuration
| Category | Parameter | Value | 
| Model Architecture | Vocabulary Size | 49,152 | 
| Hidden Layers | 28 | |
| Attention Heads | 16 | |
| Key-Value Heads | 8 | |
| Head Dimension | 128 | |
| Hidden Size | 2,048 | |
| Intermediate Size | 6,144 | |
| Max Position Embeddings | 4,096 | |
| Tie Word Embeddings | True | |
| Hidden Activation | SwiGLU | |
| RoPE Theta | 50,000.0 | |
| RMS Norm Epsilon | 1e-6 | |
| Training Configuration | Parallelism Strategy | DDP | 
| Activation Checkpointing | False | |

## 6.3 Scaling Analysis
Detailed experimental setup, scaling curves, throughput analysis, scaling efficiency metrics, and per-node configurations are provided in Appendix H.3. Training system configuration details, including software versions and FSDP/NCCL parameters, are also documented in Appendix H.3.

## H.3.1 Experimental Setup
| Model Configuration | |
| Parameters | 7 billion | 
| Architecture | Llama (32 layers, 4096 hidden dim, 32 attn heads) | 
| Sequence Length | 4096 tokens | 
| Vocabulary Size | 49,152 tokens | 
| Activation Function | SwiGLU | 
| Position Embedding | RoPE (Rotary Position Embedding) | 
| Normalization | RMSNorm | 
| Training Configuration | |
| Parallelism Strategy | FSDP with ZeRO Stage 3 (full parameter sharding) | 
| Precision | BF16 mixed precision with TF32 matrix multiplications |

## 3.1 Dense Transformer
To address these challenges and enhance the performance of pre-trained models, various modifications have been made to the vanilla Transformers, often related to the self-attention mechanism, layer normalization, activation functions and position embeddings.

