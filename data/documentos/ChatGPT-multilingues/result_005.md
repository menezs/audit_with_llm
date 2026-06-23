## European Portuguese Benchmarks.
Evaluation benchmarks for pt-PT have been developed using a variety of approaches. Some benchmarks are derived via MT from English resources; for example, PORTULAN ExtraGLUE Osório et al. (2024) builds on the GLUE Wang et al. (2019) and SuperGLUE Wang et al. (2020), enabling Portuguese models to be evaluated on tasks originally designed for English. Other benchmarks are manually translated to preserve subtle linguistic distinctions.

## **1. Introduction**
In this paper, we contribute to enriching the set of benchmarks publicly available for Portuguese by relying on MT applied to tasks from the well-known GLUE (Wang et al., 2018) and SuperGLUE (Wang et al., 2019) benchmarks, which were originally developed for English. We discuss the issues encountered with our approach and provide versions of several tasks for European (pt-PT) and Brazilian (pt-BR) Portuguese, which altogether we named PORTULAN ExtraGLUE.

## **4. PORTULAN ExtraGLUE**
In fact, the inner workings of MT and the differences between languages (in our case, English and Portuguese) may impact the validity of the gold labels in supervised tasks. This is something we analyze in this section before providing details on the PORTULAN ExtraGLUE datasets we obtained. 

For MT, we use DeepL[4] , a commercial MT tool that tailors translation to two Portuguese variants, European (pt-PT) and Brazilian (pt-BR).

## **5. Albertina LoRA Models**
We train and make available a set of fine-tuned lowrank adaptations of Albertina-based language models. For several PORTULAN ExtraGLUE datasets, we fine-tune a 1.5B Albertina language model for two Portuguese variants, European (pt-PT) and Brazilian (pt-BR). The resulting models are a practical validation for the created datasets.

## **Acknowledgements**
We contribute an open benchmark suite to support the development of the neural processing of Portuguese. In this initial version, this suite comprises 14 datasets for downstream tasks of various types, including single sentence tasks, similarity tasks, inference tasks, and reasoning tasks. To kick-start benchmarking for this language, these datasets were machine-translated from mainstream benchmarks in the literature and designated as PORTULAN ExtraGLUE.

## **Abstract**
The resulting PORTULAN ExtraGLUE benchmark is a basis for research on Portuguese whose improvement can be pursued in future work. Similarly, the respective fine-tuned neural language models, developed with a low-rank adaptation approach, are made available as baselines that can stimulate future work on the neural processing of Portuguese. All datasets and models have been developed and are made available for two variants of Portuguese: European and Brazilian.

## References
- PORTULAN ExtraGLUE datasets and models: kick-starting a benchmark for the neural processing of Portuguese. In Workshop on Building and Using Comparable Corpora (BUCC) @ LREC-COLING 2024, P. Zweigenbaum, R. Rapp, and S. Sharoff (Eds.), pp. 24–34. External Links: Link Cited by: §2.
- Broken words, broken performance: effect of tokenization on performance of llms. External Links: 2512.21933, Link Cited by: §3.2.4.

## **4.4. Machine-translated tasks**
Table 1: PORTULAN ExtraGLUE datasets. For each task, we include the size of each partition, the number of tokens in each Portuguese variant, and results from the sample analysis in percentages (mt _e_ = machine translation errors, lab _e_ = corrupted labels, and low _q_ = low-quality translated samples). 

of the ReCoRD task on named entities and the issues encountered and described in Section 4.3, we abstain from translating this dataset as well.

## **4.4. Machine-translated tasks**
The set of datasets that have been translated and are part of PORTULAN ExtraGLUE[5] are included in Table 1. As mentioned in Sections 4.1 and 4.2, we leave out the CoLA and WSC datasets. 

For MNLI, we provide translations only for the matched and mismatched validation and test sets due to the excessive size of the training set[6] . Likewise, we do not translate the QQP dataset[7] .

## 1 Introduction
Multilingual initiatives such as mC4 [Xue,, 2020], BLOOM [Le Scao et al.,, 2023], MADLAD [Kudugunta et al.,, 2024], and CulturaX [Nguyen et al.,, 2024] have attempted to bridge this gap. However, their aim to support over a hundred languages simultaneously often results in limited per-language representation [Le Scao et al.,, 2023] and inconsistent data quality across languages [Kreutzer et al.,, 2022].

## Linguistics Benchmarks.
In addition, other Portuguese linguistics benchmarks are unavailable in pt-PT, such as BRoverbs Almeida et al. (2025), which evaluates the comprehension of pt-BR proverbs.

## **3. General Language Understanding Evaluation Benchmarks**
The General Language Understanding Evaluation (GLUE) tasks are meant to measure the progress toward general-purpose language understanding technologies for English. Both GLUE and SuperGLUE are aggregations of existing public datasets accompanied by a single-number performance metric and an analysis toolkit. The tasks included in these benchmarks can be grouped as follows[2] .

## G.4.3 RULER-PT
We adapted the RULER long-context benchmark (hsieh2024rulerwhatsrealcontext; kim2025rulermeasureallbenchmarking) to Portuguese, including needle-in-a-haystack (NIAH) retrieval tasks, variable tracking, and common word extraction across multiple context lengths (1K–128K tokens). Table G.22 describes each task.

## **4. PORTULAN ExtraGLUE**
Creating a Portuguese version of the tasks introduced in the previous section via machine translation (MT) requires a thoughtful understanding of the nature of each task, together with the limitations of the selected MT engine. While we are aware that, for a small subset of these tasks, Portuguesetranslated versions have already been created (Rodrigues et al., 2023), such considerations have not been taken into account.

## **2 Related Work**
The translation task has then been incoporated in the pretraining (Wang et al., 2021) of these models or even as part of the final NLU hypothesis for streamlined multilingual production systems (FitzGerald, 

4278

## 2 Related Work
In our previous work with Tucano, we presented a detailed timeline of large language model development in Portuguese (correa2025tucanoadvancingneuraltext), highlighting key milestones and models that have advanced NLP in the language up to 2024.111A timeline of releases and publications is available in github.com/Nkluge-correa/Tucano/blob/main/img/timeline.pdf. In 2025, substantial progress was made in both Portuguese-specific and multilingual language model development.

## References
- Glória: A generative and open large language model for portuguese. In Proceedings of the 16th International Conference on Computational Processing of Portuguese, PROPOR 2024, Santiago de Compostela, Galicia/Spain, March 12-15, 2024, Volume 1, P. Gamallo, D. B. Claro, A. J. S. Teixeira, L. Real, M. García, H. G. Oliveira, and R. Amaro (Eds.), pp. 441–453. External Links: Link Cited by: §1, §2.

## **4.4. Machine-translated tasks**
The first two tasks yield better results with the pt-BR variant, whereas the CoPA task achieves a better outcome in the pt-PT variant. 

Table 2: LoRA hyper-parameters. 

AX _g_ , even when the translation is correct, it does not do justice to the nature of the task, which loses its purpose (e.g., _his_ / _her_ translate the same way to Portuguese).

## 3.2.4 Quality Annotation via LLM Judges
We fine-tuned several Portuguese encoder-based models—including BERTimbau (souza2020bertimbau), BERTabaporu (costa-etal-2023-bertabaporu), RoBERTaLexPT (garcia2024crawlptlargescalecleanedportugueseweb), RoBERTaCrawlPT (garcia2024crawlptlargescalecleanedportugueseweb), and DeBERTinha (campiotti2023debertinhamultistepapproachadapt)—on the annotated datasets following the training procedure of penedo2024finewebdatasetsdecantingweb.

## European Portuguese Benchmarks.
BATS-PT Oliveira et al. (2024) is a manual translation of the lexicographic portion of the Bigger Analogy Test Set (BATS) Gladkova et al. (2016), supporting analogical reasoning while retaining language-specific nuances. In parallel, several resources are conceived directly in Portuguese, either by adapting native texts or focusing on specific tasks.

