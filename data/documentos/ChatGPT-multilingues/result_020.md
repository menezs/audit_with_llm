## **1 Introduction**
Large language models (LLMs) have become the foundation of modern natural language processing with a wide range of applications in various domains (Chang et al., 2024). The rapidly increasing deployment of LLMs raises serious concerns about data privacy (Yao et al., 2024). LLMs have been shown to memorize the training data which can be later extracted by adversaries (Carlini et al., 2023). Membership inference attacks 

> *Corresponding author: ruixuan.liu2@emory.edu

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
O LLM [Large Language Model ou, traduzindo, grande modelo de linguagem] português Amália **tem estado em constante evolução pelo consórcio de universidades portuguesas que lidera o seu desenvolvimento.**

## 2.1 Language Specialization
While most LLM development has focused on English, due to its abundant resources and research attention, several studies have shown that specializing models in a target language can yield substantial performance gains, particularly on benchmarks in that language [Gogoulou et al.,, 2024; Almeida et al.,, 2024; Abonizio et al.,, 2024; Pipatanakul et al.,, 2023; Bai et al.,, 2023; Martins et al.,, 2024; Nguyen et al.,, 2023].

## **Abstract**
Large language models (LLMs) have become the backbone of modern natural language processing but pose privacy concerns about leaking sensitive training data. Membership inference attacks (MIAs), which aim to infer whether a sample is included in a model’s training dataset, can serve as a foundation for broader privacy threats. Existing defenses designed for traditional classification models do not account for the sequential nature of text data.

## 2 Related Work
Large Language Models (LLMs) have demonstrated impressive capabilities, primarily due to extensive training on high-resource language data, leading to a performance disparity in low-resource languages (LRLs). To address this, various adaptation strategies have been explored, including continued pre-training on limited, authentic, or synthetically generated LRL corpora Joshi et al. (2024).

## 9.4 MLLMs for Law
Consequently, the development of specialized legal MLLMs becomes imperative to overcome these limitations and cater to the specific demands of the legal sector.

In this section, we address the most recent advancements of MLLMs within the domain of law.

## 3 Architectures
We will discuss the architecture of these models, typically based on the Transformer model (Vaswani et al., 2017), as well as other architectures that may have the potential to challenge such supremacy of Transformers. Organized according to the major families of architectures, the deployment of major MLLMs along the last few years are summarized in Figure 2.

## 1 Introduction
While Large Language Models (LLMs) have generally progressed remarkably, their progress in lower-resource languages has been less marked Zhang et al. (2023); Kim et al. (2024). High-resource languages form the prime focus, frequently relegating low-resource languages benchmarks to machine translation (MT) datasets.

## 7.1 Model Architecture
Following our prior work with the original Tucano series (correa2025tucanoadvancingneuraltext), we maintain a Llama-based architecture (touvron2023llama) incorporating standard components: RMSnorm for normalization (zhang2019rootmeansquarelayer), RoPE positional embeddings (su2023roformerenhancedtransformerrotary), and SwiGLU activations (shazeer2020gluvariantsimprovetransformer).

## 10.3 Ensuring Safety, Fairness, and Interpretability
This requires developing robust defense mechanisms, including techniques like adversarial training and input sanitization, to enhance MLLM resilience against malicious exploitation. Furthermore, establishing clear safety guidelines and protocols for MLLM deployment is crucial, outlining best practices for data handling, model training, and user interaction.

## References
- Towards multilingual LLM evaluation for european languages. CoRR abs/2410.08928. External Links: Link, Document, 2410.08928 Cited by: §1.
- Holmes: a benchmark to assess the linguistic competence of language models. External Links: 2404.18923, Link Cited by: §5.3, §5.3.
- SuperGLUE: a stickier benchmark for general-purpose language understanding systems. External Links: 1905.00537, Link Cited by: §2.

## **5.1 Experiment Settings**
**LLMs** : We experiment on three models including GPT-2 (124M) (Radford et al., 2019), Pythia (1.4B) (Biderman et al., 2023), and Llama-2 (7B) (Touvron and et al., 2023). This selection of models ensures a wide range of model sizes from small to large that allows us to analyze scaling effects and generalizability across different capacities. 

> 2Huggingface: vblagoje/cc_news 

> 3Huggingface: legacy-datasets/Wikipedia

## 3.1 Dense Transformer
Other MLLMs employ different architectures. For example, Qwen1.0 (Bai et al., 2023b) retains the bias in self-attention, and Gemma uses GeGLU (Team et al., 2024) instead of SwiGLU. Falcon (Almazrouei et al., 2023) and BaiChuan-13B (Yang et al., 2023b) uses ALiBi (Press et al., 2021) instead of RoPE for position embeddings.

## 3.1 Dense Transformer
MLLMs like BLOOM (Le Scao et al., 2023) and PolyLM (Wei et al., 2023) use the GeLU activation function and vanilla layer normalization, as well as ALiBi instead of RoPE for position embeddings. These architectural differences are not specific to language, but rather general improvements. BLOOM also expanded the vocabulary size to 250K to reduce the risk of under-segmenting for multilingual purposes, whereas other monolingual LLMs from the same period used much smaller vocabulary sizes, typically around 32K.

## **1. Introduction**
Neural language models are pervasive in Natural Language Processing (NLP) applications and have radically changed the state-of-the-art since the Transformer architecture (Vaswani et al., 2017) was proposed. This has given rise to encoder (Devlin et al., 2019), decoder (Radford et al., 2018), and encoder-decoder architectures (Raffel et al., 2020). To support the development of such models, several benchmarks have been created to assess their performance in several downstream tasks (Wang et al., 2018, 2019).

## 1 Overview
Large language models (LLMs) have radically transformed NLP, but the fruits of this progress have been unevenly distributed across languages (cohere2024gap). High-resource languages such as English have vast amounts of data and state-of-the-art models, whereas many low-resource languages lag far behind (hedderich-etal-2021-survey; ranathunga2021neuralmachinetranslationlowresource; joshi-etal-2020-state).

## I.1 Architecture
| Parameter | Value | 
| Total Parameters | 670,127,616 | 
| Architecture | Llama | 
| Hidden Activation | SwiGLU | 
| Normalization | RMSNorm | 
| Positional Embeddings | RoPE | 
| Hidden Layer Size () | 1,536 | 
| Feed-Forward (Intermediate) Size | 3,072 | 
| Maximum Context Length | 4,096 tokens | 
| Number of Attention Heads | 16 | 
| Number of Layers () | 28 | 
| Attention Head Dimension | 96 | 
| Number of Key/Value Heads (GQA) | 8 | 
| Tied Input/Output Embeddings | True |

## 1 Overview
In Portuguese, for example, although recent years have seen growing interest in language-specific modeling (silva2025evaluationaiethicstools; Cruz-Castaneda_Amadeus_2025), only a small number of models have been developed and released in a fully open manner. Most high-performing systems remain closed-source or provide limited transparency regarding data, training procedures, and evaluation (abonizio2025sabia3technicalreport; gaia-gemma-3-4b-2025; jurema_7b_2025).

## 3.1 Dense Transformer
LLaMA (Touvron et al., 2023b) is one of the first open foundation models that paved the way for the success of open source MLLMs. Despite using the vanilla Transformer architecture, LLaMA introduces significant modifications. It adopts pre-normalization like GPT-3 (Brown et al., 2020a), and uses RMSNorm (Zhang & Sennrich, 2019) instead of the traditional layer normalization, which eliminates the shift operation of layer normalization and improves FLOPs.

## 3.1 Dense Transformer
MLLMs tend typically to adopt the same architecture as monolingual LLMs, even in the era of pre-trained language models (Bendale et al., 2024). However, the finer details of the Transformer architecture can vary significantly when building a top performing language model, which inherently affects the performance and stability of pre-training.

