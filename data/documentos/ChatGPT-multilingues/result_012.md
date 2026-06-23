## 3 Pretraining Data
In this work, we introduce GigaVerbo-v2, an updated and substantially improved version of the original corpus. The development of GigaVerbo-v2 was informed by recent advances in corpus construction methodology, particularly the emphasis on language-specific filtering, learned quality classifiers, and synthetic data augmentation. We first survey related efforts in Portuguese corpus construction to contextualize our approach, then detail the technical pipeline used to build GigaVerbo-v2.

## 1 Overview
- 
• 
Large-scale Portuguese corpus. A 320B-token cleaned corpus with rich educational and toxicity annotations (GigaVerbo-v2), plus 9.3B synthetic tokens for domain coverage (GigaVerbo-v2 Synth). 
- 
• 
Annotation and filtering models. Educational, toxicity, and instruction-quality classifiers trained from new auxiliary datasets and released for community use. 
- 
•

## 3.2 GigaVerbo-v2: Construction
With these insights in mind, our goals for GigaVerbo-v2 were to (1) increase the overall size of the corpus, (2) improve data quality through both heuristic and learned filtering, (3) augment the corpus with high-quality synthesized data, and (4) maintain full openness and reproducibility of the entire pipeline.

## Quality filtering.
Since GigaVerbo-v2 SFT is entirely LLM-generated, we implemented a dedicated quality filtering pipeline. We first annotated 500K randomly sampled interactions using an LLM-as-a-judge prompt (Qwen2.5-32B-Instruct scoring instruction adherence on a 1–5 scale) (see Section A), then fine-tuned Qwen3-4B-Base into a regression-based quality classifier, achieving F1-macro of 0.80 (F1 of 0.98 at the 3 acceptability threshold) (see Section K for details on the training o these annotators).

## C.2 Statistics
Table C.4 summarizes the size and token counts for the two subsets of GigaVerbo-v2. The default subset comprises the primary curated corpus used for pretraining, whereas the excluded subset contains documents filtered out due to high toxicity scores. Within the default subset, we distinguish between educational content (documents with edu_int_score 3) and general web text.

## 2.2 Pretraining Corpus
Gigaverbo [Corrêa et al.,, 2024] is a recent large Portuguese corpus with more than 100M documents; it aggregates multiple Portuguese subsets from previously existing datasets and then further filters documents using a general-purpose quality classifier developed by Gigaverbo authors. The corpus was used in the train of the Tucano models, Portuguese LLMs up to 2.4B parameters trained from scratch.

## 3.2 GigaVerbo-v2: Construction
The recent landscape of corpus construction reveals several converging methodological insights that informed our development of GigaVerbo-v2:

## 3 Pretraining Data
GigaVerbo was created by aggregating a wide range of openly available Portuguese datasets hosted on Hugging Face, including web crawls, encyclopedic articles, blogs, translated conversational datasets, legal documents, and instruction-following corpora. To ensure consistency and quality, the corpus underwent exact hash deduplication and was filtered using a fine-tuned BERTimbau classifier trained on 110K GPT-4o-annotated samples, thereby removing low-quality text.

## Appendix K Instruct-Completion Quality Annotators: Details
To filter GigaVerbo-v2 SFT at scale, we fine-tuned Qwen3-4B into two quality-assessment models from 500K LLM-annotated interactions.

## 3.2.4 Quality Annotation via LLM Judges
Recent work has demonstrated that learned quality filters, particularly those based on LLM judgments, can provide more nuanced quality control than heuristic methods alone (gunasekar2023textbooksneed; penedo2024finewebdatasetsdecantingweb). Following this approach, we augment our heuristic filtering pipeline with two complementary dimensions of learned filtering: educational quality and toxicity.

## Calame.
For Calame, which focuses on predicting the last word of a passage, we see a less pronounced advantage from the Edu portion of GigaVerbo-v2. We hypothesize that this is due to the nature of the benchmark, which may not benefit as much from educational content as other benchmarks focused on reasoning or commonsense understanding.

## Abstract
Following our previous works, we now extend our dataset, GigaVerbo-v2, to a new degree of quality and scale, while also introducing a new synthetic dataset, GigaVerbo-v2 Synth, aimed at filling missing gaps in GigaVerbo-v2, and two post-training datasets, GigaVerbo-v2 SFT and GigaVerbo-v2 Preferences, that allow Portuguese LLMs to be trained in domains like retrieval augmented generation, coding, tool use, chain-of-thought reasoning, and many other domains of interest.

## 11 Conclusion
In this work, we presented Tucano 2, a fully open suite of Portuguese large language models spanning 0.5B to 3.5B parameters, accompanied by the complete stack of artifacts required for reproducible development: large-scale pretraining corpora (GigaVerbo-v2, GigaVerbo-v2 Synth), annotation and filtering models, supervised fine-tuning and preference datasets (GigaVerbo-v2 SFT, GigaVerbo-v2 Preferences), a Portuguese evaluation suite, and all training recipes and code—released under permissive licenses.

## 3.2.5 Final Data Composition
After applying the complete filtering pipeline—including text extraction, language identification, heuristic quality filtering, deduplication, and learned filtering using our trained classifiers—we performed two final post-processing steps: (1) removal of documents shorter than 50 tokens, and (2) separation of documents with a toxicity score greater than 3.

## 3.1.4 Filtering: Neural Network-Based Selection
We employed the AdamW optimizer [Loshchilov,, 2017] and learning rate of .

We also developed two additional classifiers: one for STEM-related content, ClassiCC-PT-STEM 666https://huggingface.co/ClassiCC-Corpus/ClassiCC-PT-stem-classifier, and another for identifying offensive content, ClassiCC-PT-toxic 777https://huggingface.co/ClassiCC-Corpus/ClassiCC-PT-toxic-classifier. The performance of these classifiers will be discussed in more detail in the subsequent sections.

## J.3 Data Mixture
Table J.37 details the data composition for each continual pretraining run. All mixtures are purely Portuguese, combining curated web text from GigaVerbo-v2 (filtered by education score) with synthetic augmentations from GigaVerbo-v2 Synth. This deliberate shift from the multilingual mixtures used during from-scratch pretraining is intended to maximize Portuguese-specific adaptation within a constrained compute budget.

## 4.2.2 ClassiCC Classifiers
As previously mentioned, we trained two additional classifiers for STEM content and for detecting toxic and offensive content. To achieve this, we followed the same process used for the educational classifier, annotating many documents using GPT-4o with the corresponding prompts. The F1 scores for the respective test sets are reported in Table 4, showing that all classifiers achieve similar F1 scores after binarization.

## Contents
- 1 Overview
- 2 Related Work
- 3 Pretraining Data
- 4 Tokenization
- 5 Evaluation Framework
- 6 Training Infrastructure
- 7 Pretraining
- 8 Continual Pretraining
- 9 Post-Training
- 10 Resource Consumption
- 11 Conclusion
- References
- A LLM Judge Prompts
- B Educational and Toxicity Annotators: Details
- C GigaVerbo-v2: Details and Statistics
- D GigaVerbo-v2 Synth: Details and Statistics
- E Data Ablation Study: Details
- F Tokenization: Details
- G Evaluation Framework: Details

## 1 Introduction
Multilingual initiatives such as mC4 [Xue,, 2020], BLOOM [Le Scao et al.,, 2023], MADLAD [Kudugunta et al.,, 2024], and CulturaX [Nguyen et al.,, 2024] have attempted to bridge this gap. However, their aim to support over a hundred languages simultaneously often results in limited per-language representation [Le Scao et al.,, 2023] and inconsistent data quality across languages [Kreutzer et al.,, 2022].

## 3.1.4 Filtering: Neural Network-Based Selection
for training a language model in Portuguese’., our classifiers focus on more specific objectives, such as measuring the presence of STEM-related content. We opted for these more niche objectives (STEM, educational, and toxic content) based on our preliminary tests, which indicated that broader objectives, such as evaluating overall quality of a document, can lead to inconsistencies in LLM annotation, given that the concept of “text quality” is inherently ambiguous without further specification.

