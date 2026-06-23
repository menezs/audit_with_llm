## 3.1 Dense Transformer
Other MLLMs employ different architectures. For example, Qwen1.0 (Bai et al., 2023b) retains the bias in self-attention, and Gemma uses GeGLU (Team et al., 2024) instead of SwiGLU. Falcon (Almazrouei et al., 2023) and BaiChuan-13B (Yang et al., 2023b) uses ALiBi (Press et al., 2021) instead of RoPE for position embeddings.

## H.2.2 Optimizations
We implement several optimization techniques to maximize training efficiency:

## 5.2 Overall Results
The Gemma models show good results, with Gemma 3-12B achieving the highest score () among open-weight models, showing a good understanding of pt-PT linguistics. Qwen 3-8B follows closely (), delivering competitive performance despite its smaller size, likely due to its explicit reasoning capabilities. However, all open models exhibit clear limitations in more fine-grained dimensions.

## 5.1 Baseline Language Models
We evaluate multilingual instruction-tuned LLMs with 7B–12B parameters, including fully open-source and open-weight models from major families (e.g., OLMo, Mistral, Gemma, Qwen, and LLaMA). Models were selected based on strong reported Portuguese and multilingual performance, public availability, and architectural diversity, while controlling for model scale to enable fair comparison.

## Abstract
Experiments on a diverse set of models reveal performance variability across linguistic dimensions, highlighting the need for comprehensive, variety-sensitive benchmarks that support further development of tools in pt-PT111https://github.com/AMALIA-LLM/alba-benchmark.

ALBA: A European Portuguese Benchmark for 

Evaluating Language and Linguistic Dimensions in Generative LLMs

## **5.1 Experiment Settings**
**Implementation** . We conduct full fine-tuning for GPT-2 and Pythia. For computing efficiency, Llama-2 fine-tuning is implemented using LowRank Adaptation (LoRA) (Hu et al., 2022a) which leads to ~4.2M trainable parameters. Additionally, we use subsets of 3K samples to fine-tune the LLMs. The data used to train DuoLearn’s reference model is disjoint from either the target model’s or the reference attack model’s training data. We present additional implementation details in Appendix C.1. 

22876

## References
Gemma Team, Thomas Mesnard, Cassidy Hardin, Robert Dadashi, Surya Bhupatiraju, Shreya Pathak, Laurent Sifre, Morgane Rivière, Mihir Sanjay Kale, Juliette Love, et al.
Gemma: Open models based on gemini research and technology.
*arXiv preprint arXiv:2403.08295*, 2024.
- Team (2023) InternLM Team. Internlm: A multilingual language model with progressively enhanced capabilities, 2023.

## 3.1 Dense Transformer
Additionally, LLaMA chooses SwiGLU, following PaLM (Chowdhery et al., 2022), to enhance performance, and Rotary Position Embedding (RoPE) (Su et al., 2024), following GPTNeo (Black et al., 2021), instead of standard absolute position embeddings to support long-context extension. LLaMA also removes the linear bias of the feed-forward networks and self-attention mechanism.

## H.2 Software Stack: the Foundry
vLLM (kwon2023efficient): Provides high-throughput, memory-efficient inference for large language models. We use vLLM for all inference-intensive tasks, including synthetic data generation and LLM-based annotation, achieving up to 4× higher throughput than standard Hugging Face inference via techniques such as PagedAttention and continuous batching. 
- 
•

## 3.1 Dense Transformer
Another MLLM FuxiTranyu (Sun et al., 2024) makes a balance between performance and training efficiency, using GeLU activation function and RMSNorm. Similar to BLOOM, FuxiTranyu expands the vocabulary size to 250K to fit the multilingual corpora.

## **5.1 Experiment Settings**
**LLMs** : We experiment on three models including GPT-2 (124M) (Radford et al., 2019), Pythia (1.4B) (Biderman et al., 2023), and Llama-2 (7B) (Touvron and et al., 2023). This selection of models ensures a wide range of model sizes from small to large that allows us to analyze scaling effects and generalizability across different capacities. 

> 2Huggingface: vblagoje/cc_news 

> 3Huggingface: legacy-datasets/Wikipedia

## 3.4 Data Ablation Study
Even with a much smaller compute budget (46B tokens) compared to other models (e.g., Curió seen 1 trillion tokens of pretraining and 150 billion tokens of continual pretraining, Llama-3.2-1B seen 9 trillion tokens of pretraining), the models trained on GigaVerbo-v2 and GigaVerbo-v2 Synth achieve competitive performance across all evaluated benchmarks (see Appendix E).

## 7.6 Toward Continual Pretraining
While models like Sabiá and Curió have reported significant performance gains, other efforts have shown only modest improvements or even performance degradation on certain tasks (cruzcastaneda2025amadeusverbotechnicalreportpowerful; gaia-gemma-3-4b-2025). These mixed results suggest that continual pretraining is not guaranteed to succeed when applied naively, and that careful design of data mixtures, learning rate schedules, and training duration is critical for effective adaptation.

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

## 1 Overview
In Portuguese, for example, although recent years have seen growing interest in language-specific modeling (silva2025evaluationaiethicstools; Cruz-Castaneda_Amadeus_2025), only a small number of models have been developed and released in a fully open manner. Most high-performing systems remain closed-source or provide limited transparency regarding data, training procedures, and evaluation (abonizio2025sabia3technicalreport; gaia-gemma-3-4b-2025; jurema_7b_2025).

## 5.2 Overall Results
Overall, fully open models achieve lower scores. OLMo-2 performs poorly due to its monolingual (English-only) training. Multilingual models such as Euro-LLM and Apertus-8B perform better, but still lag behind the strongest open-weight models. AMALIA, tailored for European Portuguese (pt-PT), achieves the strongest results among fully open models, even outperforming the larger Gemma 3-12B in culturally bound semantics and lexicology, highlighting the benefits of language-specific specialization.

## References
- Gemma 2: improving open language models at a practical size. CoRR abs/2408.00118. External Links: Link, Document, 2408.00118 Cited by: Table 3.
- Advancing generative AI for portuguese with open decoder gervásio PT. CoRR abs/2402.18766. External Links: Link, Document, 2402.18766 Cited by: Table 3.
- Large language models lack understanding of character composition of words. External Links: 2405.11357, Link Cited by: §3.2.4, §5.3, §5.3.

## 3.1 Dense Transformer
MLLMs like BLOOM (Le Scao et al., 2023) and PolyLM (Wei et al., 2023) use the GeLU activation function and vanilla layer normalization, as well as ALiBi instead of RoPE for position embeddings. These architectural differences are not specific to language, but rather general improvements. BLOOM also expanded the vocabulary size to 250K to reduce the risk of under-segmenting for multilingual purposes, whereas other monolingual LLMs from the same period used much smaller vocabulary sizes, typically around 32K.

## 9.2 MLLMs for Computer Science
The CodeLlama (Rozière et al., 2023) release introduces a series of models with 7B, 13B and 34B parameters. These base models are initialized from Llama 2 and then trained on 500B tokens of code. Meta subsequently fine-tuned these base models into two distinct flavors: a Python specialist variant (with an additional 100B tokens) and an instruction fine-tuned version capable of comprehending natural language instructions. These models exhibit state-of-the-art performance across various programming languages.

## 5.4 Unified Suite Design
This two-tier design enables researchers to track model progress efficiently during early pretraining (Easy Set) while also assessing advanced capabilities as training progresses (Hard Set). Comprehensive evaluation results and comparisons are provided in Appendix G.3.

