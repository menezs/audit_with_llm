## Abstract
As Large Language Models (LLMs) expand across multilingual domains, evaluating their performance in under-represented languages becomes increasingly important. European Portuguese (pt-PT) is particularly affected, as existing training data and benchmarks are mainly in Brazilian Portuguese (pt-BR).

## **1. Introduction**
In this paper, we contribute to enriching the set of benchmarks publicly available for Portuguese by relying on MT applied to tasks from the well-known GLUE (Wang et al., 2018) and SuperGLUE (Wang et al., 2019) benchmarks, which were originally developed for English. We discuss the issues encountered with our approach and provide versions of several tasks for European (pt-PT) and Brazilian (pt-BR) Portuguese, which altogether we named PORTULAN ExtraGLUE.

## European Portuguese Benchmarks.
Evaluation benchmarks for pt-PT have been developed using a variety of approaches. Some benchmarks are derived via MT from English resources; for example, PORTULAN ExtraGLUE Osório et al. (2024) builds on the GLUE Wang et al. (2019) and SuperGLUE Wang et al. (2020), enabling Portuguese models to be evaluated on tasks originally designed for English. Other benchmarks are manually translated to preserve subtle linguistic distinctions.

## 1 Introduction
Existing evaluation frameworks for pt-PT suffer from two major limitations. First, most benchmarks are English-centric or rely on machine translation from English Lai et al. (2023); Thellmann et al. (2024). While MT offers a scalable and convenient solution, it introduces a systemic bias that obscures language-specific phenomena such as wordplay, rhyme, or idiomatic expressions, making it unsuitable for fine-grained linguistic evaluation.

## European Portuguese Benchmarks.
While translation enables rapid expansion of benchmarks across languages, many linguistic phenomena do not transfer cleanly, potentially compromising evaluation validity. This limitation has motivated the creation of resources designed natively in Portuguese. ALBA addresses this challenge by covering multiple linguistic dimensions and being developed entirely in pt-PT from the outset.

## 1 Introduction
In this work, we focus on Portuguese, a language that remains underexplored in LLM research. Despite being the fifth most spoken language worldwide, Portuguese still has a limited amount of large-scale pretraining corpus. To address this, we investigate methods for constructing high-quality Portuguese corpora through large-scale web crawls from Common Crawl, applying various preprocessing and filtering techniques.

## Abstract
We show that adapting a model to the target language leads to performance improvements, reinforcing the importance of high-quality, language-specific data. While our case study focuses on Portuguese, our methods are applicable to other languages, offering insights for multilingual LLM development.

## 3.1.1 Retrieving Portuguese Pages
Common Crawl periodically snapshots the web and offers metadata for each document in the snapshot, including language statistics computed using the CLD2 Naïve Bayesian classifier333https://github.com/CLD2Owners/cld2. On average, Portuguese accounts for approximately 2% of the pages in any given crawl. Using the provided metadata, we filter and select only the pages that include Portuguese in their language list.

## Abstract
Multilingual large language models (LLMs) often demonstrate a performance gap between English and non-English languages, particularly in low-resource settings. Aligning these models to low-resource languages is essential yet challenging due to limited high-quality data. While English alignment datasets are readily available, curating equivalent data in other languages is expensive and time-consuming.

## **Abstract**
Leveraging research on the neural modelling of Portuguese, we contribute a collection of datasets for an array of language processing tasks and a corresponding collection of fine-tuned neural language models on these downstream tasks. To align with mainstream benchmarks in the literature, originally developed in English, and to kick start their Portuguese counterparts, the datasets were machine-translated from English with a state-of-the-art translation engine.

## **Bibliographical References**
- Junjie Hu, Sebastian Ruder, Aditya Siddhant, Graham Neubig, Orhan Firat, and Melvin Johnson. 2020. XTREME: A massively multilingual multitask benchmark for evaluating cross-lingual generalisation. In _Proceedings of the 37th International Conference on Machine Learning_ , volume 119 of _Proceedings of Machine Learning Research_ , pages 4411–4421. PMLR.

## **2 Related Work**
There have been exceptions, such as SQuAD (Rajpurkar et al., 2016) and XQuAd (Artetxe et al., 2019), ATIS (Price, 1990), its Hindi and Turkish extension (Upadhyay et al., 2018), and MultiATIS++ (Xu et al., 2020), and Snips (Coucke et al., 2018) with its addition of French (Saade et al., 2019), where researchers have extended popular English benchmark datasets to new languages.

## **4. PORTULAN ExtraGLUE**
In fact, the inner workings of MT and the differences between languages (in our case, English and Portuguese) may impact the validity of the gold labels in supervised tasks. This is something we analyze in this section before providing details on the PORTULAN ExtraGLUE datasets we obtained. 

For MT, we use DeepL[4] , a commercial MT tool that tailors translation to two Portuguese variants, European (pt-PT) and Brazilian (pt-BR).

## 3 Architectures
As large language models can excel in English, their performance varies though across the other languages. Accordingly, there is a growing need to advance multilingual large language models in order to ensure a balanced performance across a broader range of languages. Against this context, the goal of the present section is to provide a thorough examination of both LLMs and MLLMs.

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
Neste relatório, “apresentamos um LLM que prioriza a língua portuguesa europeia e o seu contexto cultural”, lê-se no documento, q**ue refere que o Amália utiliza dados do arquivo.pt e dados pós-treino preparados especificamente para o português europeu.**

## 1 Introduction
European Portuguese (pt-PT) exemplifies this issue, as data is overwhelmingly dominated by Brazilian Portuguese (pt-BR), leading to systematic biases in which pt-PT is frequently conflated with pt-BR during both training and evaluation. As a result, various assessments provide only a partial, and often misleading, picture of LLM capabilities for the pt-PT variety.

## 1 Overview
Multilingual models still exhibit large performance gaps across underrepresented languages (virtanen2019multilingualenoughbertfinnish; Martin_2020; armengolestape2021multilingualmodelsbestchoice; Corr_a_2025), and reliance on closed, compute-intensive foundations limits adoption in resource-poor settings. It is worth further stressing the (un)reproducibility aspect.

## **2. Related Work**
Producing benchmarks to evaluate language models in downstream tasks is a daunting endeavor. The more complex the task, the more difficult it is to produce quality data that can be used to train models in a fine-tuning approach and test their capabilities. While highly resourced languages, such as English, include quite elaborate benchmarks (Wang et al., 2018, 2019), few evaluation datasets are available for other, less-resourced languages.[

## **3. General Language Understanding Evaluation Benchmarks**
The General Language Understanding Evaluation (GLUE) tasks are meant to measure the progress toward general-purpose language understanding technologies for English. Both GLUE and SuperGLUE are aggregations of existing public datasets accompanied by a single-number performance metric and an analysis toolkit. The tasks included in these benchmarks can be grouped as follows[2] .

## 1 Overview
Our models achieve strong gains over prior open Portuguese baselines and outperform similarly sized multilingual models across multiple Portuguese benchmarks. Finally, we release a comprehensive evaluation harness for Portuguese that supports assessment at both early and late training stages, including long-context settings.

In summary, our main contributions are:

