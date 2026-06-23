## 4 Tokenization
As previously noted in prior work (finardi2021berta; larcher2023cabrita; correa2024teenytinyllama), the efficiency of a tokenization scheme in compressing a given language directly affects the training cost of the corresponding language model. A tokenizer specifically tailored to a target domain can significantly reduce the number of tokens required to encode text (larcher2023cabrita; correa2024teenytinyllama), thereby reducing training time, inference latency, and computational costs.

## 4.2 Evaluation Results
We evaluated our tokenizer alongside several recent multilingual and Portuguese-adapted models on a corpus of 600,000 Portuguese words. Table 1 presents a summary of key results. Our Tucano 2 tokenizer achieves the lowest fertility (1.51) and highest compression efficiency (2.88 characters per token), outperforming all compared tokenizers. Detailed evaluation results on mixed (Portuguese, English, and code) data, as well as compute cost estimates based on fertility values, are provided in Appendix F.

## 4.1 Training Procedure
We trained our tokenizer using the SentencePiece library (kudo2018sentencepiece), an unsupervised text tokenizer that enables purely end-to-end systems without language-specific pre- or post-processing. SentencePiece is implemented in C++ with multi-threaded training support, allowing efficient processing of large-scale corpora. We constructed a training corpus with a 40-40-20 mixture of Portuguese, English, and code:

## F.3 Computational Cost Analysis
The reduced computational cost of our tokenizer yields substantial computational savings during training. Following the compute-estimation methodology of ali2024tokenizer, we estimate the FLOPs required to train a model under a fixed token budget of 500 billion tokens. The compute cost is approximated as:

| (1) | 

where:

## **2.1.1 GPT-4o**
For instance, the tokenizer reduces the number of tokens required for Hindi by 2.9 times—from 90 to 31—and achieves similar efficiency gains across other languages, such as German (1.2x fewer tokens), English (1.1x fewer tokens), and Vietnamese (1.5x fewer tokens). These reductions not only streamline processing but also reduce the cost and time associated with non-English language tasks, which makes GPT-4o 50% cheaper to use via the API.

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

## **5.1. Set up**
First, we adapt each task example for tokenization regarding their input components. For this, we concatenate the input features with a special token separator. On the MRPC and STS-B similarity tasks, we concatenate the first and second sentences. On the CB and RTE inference tasks, the hypothesis and premise; on QNLI, the sentence and question. For the BoolQ Question-answering task, we concatenate the passage and question; for MultiRC, the paragraph, question, and answer, truncating the paragraph if needed.

## F.3 Computational Cost Analysis
Table F.12 summarizes the estimated compute costs for training a model (28 layers, hidden size 1,536, maximum sequence length 4,096, batch size 512) on 500 billion tokens using different tokenizers. Our tokenizer requires approximately FLOPs, compared to FLOPs for Qwen3 and FLOPs for Granite, corresponding to compute savings of roughly 30% and 34%, respectively.

## 2.4 Continued Pretraining
Recent frontier models train hundreds of billions of parameters on tens of trillions of tokens. Naturally, such training runs have a high computational cost. In this scenario, continued pretraining emerges as a strategy for improving results with fewer computation resources.

## F.2 Evaluation on Mixed-Language Text
To assess tokenizer performance on our intended pretraining mixture, we evaluated all tokenizers on a mixed corpus of 600,000 words comprising Portuguese, English, and code snippets in proportions representative of our training data. Results are presented in Table F.11.

## 7.1 Multilingual Tokenizer Evaluation
The extrinsic evaluation evaluates the impact of the tokenizer on the performance of LLMs, with respect to downstream tasks performance and computational costs.

The research found that tokenizers trained with a balanced share across languages achieve better fertility and parity scores. The impact of worst, higher fertility will increase computational costs.

## H.2 Software Stack: the Foundry
Datasets (lhoest-etal-2021-datasets): Provides efficient data loading and processing for large-scale corpora, with support for streaming, memory-mapped access, and distributed caching. We use Datasets extensively for managing training data and evaluation benchmarks. 
- 
• 
SentencePiece (kudo2018sentencepiece): Implements unsupervised text tokenization with efficient training on large corpora. 
- 
•

## F.3 Computational Cost Analysis
- 
• 
is the total computational cost (in FLOPs) to train on a given token count, 
- 
• 
is the number of transformer layers, 
- 
• 
is the hidden (embedding) dimension of the model, 
- 
• 
is the input sequence length, 
- 
• 
is the vocabulary size, and 
- 
• 
is the total number of tokens in the training dataset. 

The expression inside the parentheses in Equation equation 1 decomposes the per-token cost into three components:

## 5.3 Results Analysis
This contrast in performance may be attributed to the way LLMs process natural language, specifically the segmentation of words into tokens. Although tokenization can enhance performance on tasks involving syntax and grammatical structures Choudhary et al. (2025); Waldis et al. (2024); Warstadt et al. (2023), it can adversely affect others, such as word insertion and retrieval, as well as character counting, insertion, and deletion Shin and Kaneko (2024).

## 7.1 Multilingual Tokenizer Evaluation
A tokenizer plays an important role for supporting multilingual processes in LLMs, as tokenizers separate sentences into tokens and map them into numerical ids that are the input for MLLMs. Tokenizers that supports multilingual tokens are crucial to enhance the performance of MLLMs.

## 4 Tokenization
Building on our previous experience with Portuguese-only tokenizers, we extended our focus to include a multilingual mixture of Portuguese, English, and code. This decision was motivated by our training mixture, which incorporates high-quality English and code data alongside Portuguese content (see Section 7). An efficient tokenizer that handles all three domains enables us to leverage these resources without introducing data outside our tokenizer’s domain.

## 10.4 Towards Efficient and Sustainable MLLMs
Research should prioritize developing more efficient training algorithms, including techniques like sparse training, pruning, and quantization, as well as exploring lightweight model architectures and model compression methods such as knowledge distillation. Furthermore, investigating hardware acceleration strategies, including specialized hardware and distributed training, can significantly reduce computational costs.

## 4.2 Evaluation Results
These efficiency gains compound across pretraining, fine-tuning, and inference, making our tokenizer a cost-effective option for Portuguese language modeling.

## 8.6 Compute-Performance Tradeoff
Figure 6 plots aggregate NPM against total compute (, where is the parameter count and is the total number of tokens processed, including both pretraining and continual pretraining). These results underscore the cost-effectiveness of continual pretraining as a strategy for adapting strong multilingual foundations to low-resource languages: rather than training from scratch, a modest additional investment on top of a well-pretrained base yields substantial gains.

## 2.4 Continued Pretraining
This approach has gained popularity, being employed in specializing models in code [Roziere et al.,, 2023], medicine [Labrak et al.,, 2024; Chen et al.,, 2023] and law [Colombo et al.,, 2024; Wu et al.,, 2023].

Such specialization also occurs at language level. In special in the Portuguese context, Sabiá [Pires et al.,, 2023] showed that is possible to have considerable gains with a fraction of the computational resources using such strategy.

