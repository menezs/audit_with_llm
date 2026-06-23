## ClassiCC-PT.
The resulting corpus contains approximately 120 billion tokens and achieves performance comparable to industrial-grade corpora such as ClueWeb22, despite being constructed entirely from open infrastructure using publicly reproducible methods. ClassiCC-PT and its accompanying resources, including learned filters for Portuguese and the Curió model family, are openly released on Hugging Face.

## 1 Introduction
- 
•
We introduce ClassiCC-PT, a large web corpus in Portuguese with 120B tokens. We demonstrate that our dataset is competitive with other industry-grade corpora of the same size [Overwijk et al.,, 2022]. 
- 
•
We analyze how various data processing techniques and selection strategies influence the performance of large language models (LLMs) during continued pretraining. 
- 
•

## 4.4 Training from Scratch x Continued Pretraining
Our model, trained from scratch on 120 billion Portuguese tokens, achieves an NPM of 11.7. Doubling the training size by performing an additional epoch on the ClassiCC-PT dataset yields an extra 3.2 NPM points, bringing the total to 14.9. This score is comparable to that achieved by Tucano 1.1B [Corrêa et al.,, 2024], which is expected, as both models were trained on a similar number of Portuguese tokens, although using different datasets.

## 2.1 Language Specialization
Tucano Corrêa et al., [2024] introduces models with up to 2.4 billion parameters, leveraging Gigaverbo, a mixture of datasets refined using custom classifiers. This work presents Curió 1.1B, a model trained on 120 billion unique tokens. Curió operates at a scale comparable to Tucano but is initialized from TinyLlama 1T [Zhang et al.,, 2024] rather than being trained from scratch.

## 3.2 GigaVerbo-v2: Construction
- 
• 
Language-specific filtering: Works such as ClassiCC-PT and FineWeb 2 demonstrate that language-specific filtering pipelines outperform multilingual, English-centric approaches (almeida2025buildinghighqualitydatasetsportuguese; penedo2025fineweb2pipelinescale). 
- 
•

## Abstract
Abstract. The performance of large language models (LLMs) is deeply influenced by the quality and composition of their training data. While much of the existing work has centered on English, there remains a gap in understanding how to construct effective training corpora for other languages. We explore scalable methods for building web-based corpora for LLMs. We apply them to build a new 120B token corpus in Portuguese that achieves competitive results to an industrial-grade corpus.

## 4.2.1 Rule-Based Selection
All models were trained following a consistent methodology, starting from the TinyLlama checkpoint, which had been pretrained on 1 trillion tokens. The initial dataset contained a total of 120 billion tokens, which was reduced to 93 billion unique tokens after applying the MassiveWeb filtering rules. Further applying the C4 rules reduced the dataset size to 78 billion unique tokens.

## 4.4 Training from Scratch x Continued Pretraining
| Model | Starting | Tokens | Poeta | Training | 
|---|---|---|---|---|
| Weights | Trained | (NPM) | Dataset | |
| Curió 1.1B | TinyLlama 1T | 1T EN + 120B PT | 27.1 | ClassiCC-PT (1 epoch) | 
| Ours ( from scratch) | Scratch | 120B PT | 11.7 | ClassiCC-PT (1 epoch) | 
| Ours ( from scratch) | Scratch | 240B PT | 14.9 | ClassiCC-PT (2 epoch) | 
| Tucano 1.1B | Scratch | 250B PT | 14.9 | Gigaverbo (1.5 epochs) | 
| TinyLlama 1T | Scratch | 1T EN | 17.4 | SlimPajama - 1T tokens |

## Curió.
Meanwhile, Curió-Edu (almeida2025curioedu7bexaminingdata) focuses training on educational and STEM-filtered subsets of the corpus (roughly 20 billion tokens). Despite using only 10% of the data and 20% of the compute, Curió-Edu-7B reportedly outperforms the full-corpus Curió-7B on Portuguese benchmarks, highlighting the value of domain-focused curation. Both model families are openly released on Hugging Face under the ClassiCC-PT project.

## ClassiCC-PT.
Developed by almeida2025buildinghighqualitydatasetsportuguese, ClassiCC-PT is built directly from raw Common Crawl snapshots using a principled and fully auditable pipeline inspired by the FineWeb series (penedo2024finewebdatasetsdecantingweb; penedo2025fineweb2pipelinescale).

## Curió.
The Curió family (almeida2025buildinghighqualitydatasetsportuguese) represents a continued pretraining approach that adapts English LLaMA models (TinyLLaMA-1T and LLaMA-2-7B) to Portuguese. Curió-1B and Curió-7B are trained on approximately 150 billion tokens drawn primarily from the ClassiCC-PT corpus, leveraging cross-lingual transfer to inherit structural knowledge from their English base models.

## 4.2.3 Neural Network-Based Selection
We conducted an experiment using a mixture of datasets to assess whether the educational and STEM-focused documents contributed valuable information to the model. The baseline dataset for this comparison was a subset of the ClueWeb dataset, containing a total of 80 billion tokens. We then created a mixed dataset by combining this ClueWeb subset with the educational and STEM documents from ClassiCC-PT, increasing the total token count to approximately 100 billion.

## 3 Pretraining Data
At the time of its release, GigaVerbo was among the largest openly available Portuguese text corpora, alongside other notable efforts such as ClassiCC-PT (almeida2025buildinghighqualitydatasetsportuguese), Jabuticaba (Cruz-Castaneda_Amadeus_2025), and CrawlPT (garcia2024crawlptlargescalecleanedportugueseweb).

## 3.2.4 Quality Annotation via LLM Judges
The best-performing models achieved competitive results: BERTimbau-large-cased obtained a macro F1 score of 0.57 on the 5-class educational quality task (0.79 F1 when binarized), while BERTabaporu-large-uncased achieved a macro F1 score of 0.60 on the 5-class toxicity task (0.70 F1 when binarized). These results are comparable to those reported by penedo2024finewebdatasetsdecantingweb and almeida2025buildinghighqualitydatasetsportuguese for similar filtering tasks in English and Portuguese, respectively.

## 4.3 Comparison with Other Datasets
Finally, we compare our dataset with two other Portuguese corpora of similar size, emphasizing the differences in their construction processes and performance outcomes. Figure 5 illustrates the NPM performance across mC4, ClueWeb, and ClassiCC-PT. We also name the model trained on ClassiCC-PT Curió 1.1B 101010https://huggingface.co/ClassiCC-Corpus/Curio-1.1b.

## 4.2.2 ClassiCC Classifiers
We also analyze this scenario in Table 3, assuming a threshold of 3, the same as that used in FineWeb [Penedo et al., 2024a, ]. Under this threshold, ClassiCC-PT-Edu achieves an F1 score of 0.77, which is competitive with the performance of the FineWeb-edu classifier in English.

## Quality filtering.
Samples scoring below 3.5 were removed, followed by benchmark decontamination and language filtering. The resulting dataset comprises 4.1M examples (2.15B tokens); full statistics are in Table 4.

## 3.1.2 From HTML to Text
On average, our intra-crawl deduplication process removed 40% of the remaining web pages. Table 1 shows the final token count in ClassiCC-PT for each snapshot used.

## 3.2.1 Data Extraction and Language Identification
Therefore, we limited our processing to Common Crawl dumps released after the publication dates of the external datasets we used, with a primary focus on the 2025 crawl releases. In total, after running all our quality filters, we retained  6 billion tokens of timely web content.

## 1 Overview
- 
• 
Large-scale Portuguese corpus. A 320B-token cleaned corpus with rich educational and toxicity annotations (GigaVerbo-v2), plus 9.3B synthetic tokens for domain coverage (GigaVerbo-v2 Synth). 
- 
• 
Annotation and filtering models. Educational, toxicity, and instruction-quality classifiers trained from new auxiliary datasets and released for community use. 
- 
•

