## 6 Conclusion
In summary, ALBA provides a language attuned framework to measure proficiency in linguistic-related tasks in pt-PT. Future work should expand these capabilities to additional under-represented languages and linguistic phenomena, enhancing its coverage, relevance, and utility.

## 6 Conclusion
In this work, we introduced ALBA, a linguistically grounded benchmark for pt-PT that encompasses structural, semantic, cultural, and variety-sensitive aspects of the language. Unlike previous benchmarks, ALBA broadens the scope of tasks to provide a more comprehensive evaluation of language generation and linguistic competence. ALBA includes eight linguistic dimensions and 800 expert-crafted questions, supported by a validated LLM-as-Judge framework.

## 1 Introduction
Facing the need to assess LLMs’ generative quality in pt-PT, we introduce ALBA (Automated Linguistics Benchmark for baseline Assessment), a benchmark manually created by domain experts that departs from standard binary/multiple-choice evaluation in favor of text generation in order to engage with language on multiple levels. In this work, inspired by the efforts done in other low-resource languages facing similar challenges Kim et al.

## Abstract
To address this, we introduce ALBA, a linguistically grounded benchmark designed from the ground up to assess LLM proficiency in linguistic-related tasks in pt-PT across eight linguistic dimensions, including Language Variety, Culture-bound Semantics, Discourse Analysis, Word Plays, Syntax, Morphology, Lexicology, and Phonetics and Phonology. ALBA is manually constructed by language experts and paired with an LLM-as-a-judge framework for scalable evaluation of pt-PT generated language.

## 1 Introduction
- 
• 
ALBA, a novel benchmark, created by language experts, specifically designed to evaluate the pt-PT linguistic capabilities of generative language models (Section 3); 
- 
• 
An LLM-as-a-judge framework that leverages ALBA to assess the pt-PT generation quality of LLMs (Section 4); 
- 
• 
An extensive evaluation study of LLMs, revealing fine-grained strengths and weaknesses across ALBA’s eight linguistic dimensions (Section 5).

## 1 Introduction
By moving beyond machine translation-based datasets, ALBA offers a linguistically faithful and variety-aware framework that advances the assessment of LLM proficiency in linguistic-related tasks in pt-PT.

## Abstract
Experiments on a diverse set of models reveal performance variability across linguistic dimensions, highlighting the need for comprehensive, variety-sensitive benchmarks that support further development of tools in pt-PT111https://github.com/AMALIA-LLM/alba-benchmark.

ALBA: A European Portuguese Benchmark for 

Evaluating Language and Linguistic Dimensions in Generative LLMs

## **4.4. Machine-translated tasks**
|CB|250|56|250|43.3k|pt-PT<br>pt-BR|40.4k<br>40.5k|6%<br>8%|2%<br>2%|2%<br>4%|
|AX_b_|–|–|1.1k|40.2k|pt-PT<br>pt-BR|43.3k<br>42.7k|20%<br>20%|4%<br>4%|14%<br>12%|
|AX_g_|–|–|356|8.7k|pt-PT<br>pt-BR|8.9k<br>8.8k|22%<br>20%|10%<br>6%|10%<br>8%|
|BoolQ|9.43k|3.27k|3.25k|1.93M|pt-PT<br>pt-BR|2.07M<br>2.06M|22%<br>18%|2%<br>2%|12%<br>8%|
|MultiRC|27.2k|4.85k|9.69k|12.99M|pt-PT<br>pt-BR|13.69M<br>13.65M|10%<br>10%|2%<br>4%|2%<br>4%|
|CoPA|400|100|500|19.5k|pt-PT<br>pt-BR|18.6k<br>19.3k|2%<br>2%|2%<br>2%|2%<br>2%|

## Model Selection.
| Model | ALBA | 
 | 
 | 
 | 
 | Syntax | Morphology | Lexicology | 
 | ||||||||||
| Fully open models | |||||||||||||||||||
| OLMo 2-7B OLMo et al. (2025) | 16.9 | 9.5 | 9.5 | 43.3 | 4.0 | 24.5 | 26.0 | 14.0 | 4.8 | ||||||||||
| Salamandra-7B Gonzalez-Agirre et al. (2025) | 27.4 | 27.8 | 30.5 | 52.8 | 4.8 | 26.5 | 36.3 | 29.3 | 11.5 | ||||||||||
| EuroLLM-9B Martins et al. (2024) | 38.5 | 41.0 | 40.0 | 67.0 | 11.3 | 43.3 | 44.0 | 47.5 | 13.8 | ||||||||||

## European Portuguese Benchmarks.
While translation enables rapid expansion of benchmarks across languages, many linguistic phenomena do not transfer cleanly, potentially compromising evaluation validity. This limitation has motivated the creation of resources designed natively in Portuguese. ALBA addresses this challenge by covering multiple linguistic dimensions and being developed entirely in pt-PT from the outset.

## 5.3 Results Analysis
The results in ALBA further substantiate previously reported discrepancies in the linguistic performance of LLMs, extending prior findings from linguistic benchmarks to the context of pt-PT.

## **4.4. Machine-translated tasks**
We can also compare the results with those available for a subset of tasks and the current state-ofthe-art Albertina models, as reported in Rodrigues et al. (2023). For the pt-PT variant: in MRPC we obtain 0.8969 accuracy compared to 0.9171 in the original 900M Albertina model; in STS-B we obtain a Pearson correlation of 0.8905 compared to Albertina’s 0.8801; in RTE we obtain 0.7870 accuracy against .8339; and in WNLI we obtain 0.6197 accuracy against 0.4225.

## 5.3 Results Analysis
The results obtained on ALBA are consistent with previously established trends in the evaluation of LLMs on linguistic tasks. As observed in other benchmarks Li and Wang (2024); Norman et al. (2025); Waldis et al. (2024), LLMs tend to perform well on syntactic, lexical, and discourse-level tasks, while exhibiting substantially lower performance in other linguistic dimensions.

## **5. Albertina LoRA Models**
We train and make available a set of fine-tuned lowrank adaptations of Albertina-based language models. For several PORTULAN ExtraGLUE datasets, we fine-tune a 1.5B Albertina language model for two Portuguese variants, European (pt-PT) and Brazilian (pt-BR). The resulting models are a practical validation for the created datasets.

## **5.1. Set up**
|**Task**<br>**Albertina 1.5B**<br>**pt-PT**<br>**pt-BR**|**XLM-RoBERTa-XL**<br>**pt-PT**<br>**pt-BR**|**DeBERTa-V2-XXLarge**<br>**en**|
|---|---|---|
|Single sentence<br>SST-2<br>0.9392<br>0.9450|0.9323<br>0.9392|0.9633|
|Similarity<br>MRPC<br>0.8969<br>0.9184<br>STS-B<br>0.8905<br>0.8940|0.8696<br>0.8651<br>0.8743<br>0.8734|0.9266<br>0.9170|

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
Para mitigar esta limitação, “utilizámos exames nacionais PT-PT, criámos um ‘benchmark’ linguístico e traduzimos vários conjuntos de dados” com um modelo de tradução automática (MT) dedicado de alta qualidade. “A avaliação mostrou que o Amália supera todos os modelos de código aberto anteriores no PT-PT e muitos modelos ‘open-weight’ [que partilham os pesos (parâmetros treinados)]”, conclui o relatório técnico.

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
No futuro, “iremos explorar outros métodos de aprendizagem por reforço e desenvolveremos novas combinações de dados de treino para melhorar as capacidades de raciocínio no PT-PT”. Ou seja, na prática estes resultados** indicam que o Amália está a tornar-se fiável como assistente em português europeu.**

## 3.2 Linguistic Dimensions
In this section, we present ALBA’s linguistic dimensions, along with a detailed explanation of what each dimension is designed to target.

## 5.2 Overall Results
Overall, fully open models achieve lower scores. OLMo-2 performs poorly due to its monolingual (English-only) training. Multilingual models such as Euro-LLM and Apertus-8B perform better, but still lag behind the strongest open-weight models. AMALIA, tailored for European Portuguese (pt-PT), achieves the strongest results among fully open models, even outperforming the larger Gemma 3-12B in culturally bound semantics and lexicology, highlighting the benefits of language-specific specialization.

## European Portuguese Benchmarks.
BATS-PT Oliveira et al. (2024) is a manual translation of the lexicographic portion of the Bigger Analogy Test Set (BATS) Gladkova et al. (2016), supporting analogical reasoning while retaining language-specific nuances. In parallel, several resources are conceived directly in Portuguese, either by adapting native texts or focusing on specific tasks.

