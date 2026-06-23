## 1 Overview
In this work, we introduce Tucano 2, a new generation of open Portuguese LLMs that substantially extends our earlier efforts. We construct a large-scale, high-quality Portuguese corpus of approximately 320 billion tokens, enriched with educational and toxicity annotations and complemented by 9.3 billion synthetic tokens to mitigate domain gaps. To support data curation, we develop auxiliary datasets and train specialized annotation models for educational content, toxicity, and instruction quality.

## 1 Overview
- 
• 
Large-scale Portuguese corpus. A 320B-token cleaned corpus with rich educational and toxicity annotations (GigaVerbo-v2), plus 9.3B synthetic tokens for domain coverage (GigaVerbo-v2 Synth). 
- 
• 
Annotation and filtering models. Educational, toxicity, and instruction-quality classifiers trained from new auxiliary datasets and released for community use. 
- 
•

## 2.1 Language Specialization
Tucano Corrêa et al., [2024] introduces models with up to 2.4 billion parameters, leveraging Gigaverbo, a mixture of datasets refined using custom classifiers. This work presents Curió 1.1B, a model trained on 120 billion unique tokens. Curió operates at a scale comparable to Tucano but is initialized from TinyLlama 1T [Zhang et al.,, 2024] rather than being trained from scratch.

## Experimental Setup.
We trained two 0.6B-parameter models (identical architecture to Tucano2-0.6B-Base) for 12,000 optimization steps, corresponding to approximately 25 billion tokens (global batch size: 2,097,152 tokens). Both runs used the warmup-stable-decay learning rate schedule (hagele2024scalinglawscomputeoptimaltraining) with 2,000 warmup steps, 9,000 stable steps, and approximately 1,000 cooldown steps (1-sqrt Decay). The AdamW configuration used a maximum learning rate of , while the Muon configuration used .

## Key Observations.
- 
• 
On individual Easy Set evaluations (Table I.33), Tucano2-0.6B-Base achieves best-in-class performance on ARC Challenge, Calame, and Global PIQA, highlighting strengths in science reasoning, Portuguese language modeling, and physical commonsense. 
- •
- 
• 
Despite using significantly less compute than Curió-1.1B (which trained on 1 trillion tokens of pretraining and 150 billion tokens of continual pretraining), Tucano2-0.6B-Base achieves comparable overall performance.

## 9.4.3 Long-Context Evaluation
We evaluated all post-trained models on RULER-PT at context lengths of 1,024, 2,048, and 4,096 tokens. Tucano2 models fall substantially behind Qwen3 counterparts across all lengths, with the gap widening at longer contexts (Table 7). We attribute this primarily to the absence of long-context reasoning and retrieval samples in our SFT and preference data—tasks such as multi-key KV retrieval and common word extraction require robust long-range attention that must be explicitly cultivated during training.

## 3.1.4 Filtering: Neural Network-Based Selection
Our approach to creating the classifiers is similar to the one used in Gigaverbo. [Corrêa et al.,, 2024], but our methodologies have key differences. While their classifier primarily assesses text quality in general888Tucano annotates documents with GPT-4o, asking it to score documents from 0 to 1, ’considering how reasonable, valuable, and informative this text is

## 4.2 Evaluation Results
We evaluated our tokenizer alongside several recent multilingual and Portuguese-adapted models on a corpus of 600,000 Portuguese words. Table 1 presents a summary of key results. Our Tucano 2 tokenizer achieves the lowest fertility (1.51) and highest compression efficiency (2.88 characters per token), outperforming all compared tokenizers. Detailed evaluation results on mixed (Portuguese, English, and code) data, as well as compute cost estimates based on fertility values, are provided in Appendix F.

## 4.4 Training from Scratch x Continued Pretraining
Our model, trained from scratch on 120 billion Portuguese tokens, achieves an NPM of 11.7. Doubling the training size by performing an additional epoch on the ClassiCC-PT dataset yields an extra 3.2 NPM points, bringing the total to 14.9. This score is comparable to that achieved by Tucano 1.1B [Corrêa et al.,, 2024], which is expected, as both models were trained on a similar number of Portuguese tokens, although using different datasets.

## 3.1 Dense Transformer
Following the subsequent success of GPT models (Brown et al., 2020a; Ouyang et al., 2022a), the preferred approach shifted to the decoder-only model, which excel in generation tasks. Useful pre-training of these models involves training with a substantial number of parameters, say over 7 billion, on a massive amount of tokens, over 1 trillion. This process requires extensive GPU memory and time, which represents a significant cost.

## 3 Pretraining Data
A high-quality pretraining corpus is foundational to effective language model development. In our prior work with Tucano, we introduced GigaVerbo, a large-scale Portuguese text corpus comprising over 200 billion tokens across 145 million documents (correa2025tucanoadvancingneuraltext).

## 4.4 Training from Scratch x Continued Pretraining
Figure 6 illustrates the NPM during our from-scratch training. The gains are generally increasing but show high variance. Notably, around the 200 billion tokens mark, approaching the end of the two epochs, some checkpoints demonstrate performance comparable to Tucano 1.1B, a recent Portuguese LLM trained from scratch on 250 billion tokens using the Gigaverbo dataset.

## 11 Conclusion
In this work, we presented Tucano 2, a fully open suite of Portuguese large language models spanning 0.5B to 3.5B parameters, accompanied by the complete stack of artifacts required for reproducible development: large-scale pretraining corpora (GigaVerbo-v2, GigaVerbo-v2 Synth), annotation and filtering models, supervised fine-tuning and preference datasets (GigaVerbo-v2 SFT, GigaVerbo-v2 Preferences), a Portuguese evaluation suite, and all training recipes and code—released under permissive licenses.

## 8.1 Motivation
While our multi-stage training recipe for Tucano2-0.6B-Base yields strong Easy Set performance (Section 7), Hard Set capabilities—such as advanced reasoning and exam-based question answering—require training volumes exceeding 660B–1T tokens (Section 5), a scale difficult to achieve from scratch for low-resource languages under constrained compute budgets.

## Benchmark Performance.
We evaluated Tucano2-0.6B-Base at regular intervals (10B token checkpoints) using our two-tier evaluation suite (Section 5). On the Easy Set—which provides reliable signals at early training stages—the model exhibits steady improvement throughout training (Figure 3). The final checkpoint achieves an aggregate NPM score of 40.28, substantially outperforming Qwen3-0.6B-Base (26.41) and Qwen2.5-0.5B (18.70) despite using a much smaller Portuguese-specific training corpus.

## 1 Overview
In correa2025tucanoadvancingneuraltext, we started the Tucano series. While the TTL pair was trained up to the theoretical optimal-compute allocation set by hoffmann2022training—20 tokens parameter—this series, we opted to follow certain results from the literature that showed that models past a certain size ( 400 million parameters) tend to endure saturation for longer (biderman2023pythia; touvron2023llama), hence, leading us to experiment with more prolonged training runs.

## 9.4.1 Instruct Variants
However, Tucano2 models lag behind on Instruction Following (IFEval-PT) and Coding (HumanEval), where models such as Qwen3-4B (79.33 IF, 86.59 Code) maintain clear advantages. This gap reflects limitations in our data mixture. For instance, GigaVerbo-v2 SFT does not contain samples designed to ”benchmax” IFEval-style prompts, and has a limited volume of coding-specific training samples (4%).

## 1 Overview
Diverse SFT data. A large supervised fine-tuning collection spanning coding, tool calling, structured output, reasoning, and mathematics (GigaVerbo-v2 SFT). 
- 
• 
Dual-reasoning preference dataset. A new resource for preference optimization that captures complementary aspects of reasoning quality (GigaVerbo-v2 Preferences). 
- 
• 
Tucano 2 model family. Open Portuguese foundation models from 0.5B–3.5B parameters that outperform most prior Portuguese models of similar size (Tucano 2). 
- 
•

## 2.2 Pretraining Corpus
Gigaverbo [Corrêa et al.,, 2024] is a recent large Portuguese corpus with more than 100M documents; it aggregates multiple Portuguese subsets from previously existing datasets and then further filters documents using a general-purpose quality classifier developed by Gigaverbo authors. The corpus was used in the train of the Tucano models, Portuguese LLMs up to 2.4B parameters trained from scratch.

## D.2 Statistics
We employed three models from the Qwen2.5 family to balance generation quality and computational efficiency. Table D.6 summarizes the number of examples and total tokens produced by each generator.

| Generator | Examples | Total Tokens | 
| Qwen2.5-32B-Instruct | 7,719,118 | 6,484,418,687 | 
| Qwen2.5-14B-Instruct | 1,806,691 | 1,625,788,204 | 
| Qwen2.5-7B-Instruct | 1,711,737 | 1,211,544,076 | 
| Total | 11,237,546 | 9,321,750,967 |

