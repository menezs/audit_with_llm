## 1 Overview
These initiatives exemplify a growing movement toward transparent, reproducible LLM research, in which models are accompanied by the artifacts needed for inspection, verification, and retraining. Nevertheless, such fully open efforts remain rare, particularly for low-resource languages, underscoring a critical gap—and an opportunity—for projects that prioritize openness and reproducibility.

## Abstract
We show that adapting a model to the target language leads to performance improvements, reinforcing the importance of high-quality, language-specific data. While our case study focuses on Portuguese, our methods are applicable to other languages, offering insights for multilingual LLM development.

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
O LLM [Large Language Model ou, traduzindo, grande modelo de linguagem] português Amália **tem estado em constante evolução pelo consórcio de universidades portuguesas que lidera o seu desenvolvimento.**

## Abstract
Experiments on a diverse set of models reveal performance variability across linguistic dimensions, highlighting the need for comprehensive, variety-sensitive benchmarks that support further development of tools in pt-PT111https://github.com/AMALIA-LLM/alba-benchmark.

ALBA: A European Portuguese Benchmark for 

Evaluating Language and Linguistic Dimensions in Generative LLMs

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
No futuro, “iremos explorar outros métodos de aprendizagem por reforço e desenvolveremos novas combinações de dados de treino para melhorar as capacidades de raciocínio no PT-PT”. Ou seja, na prática estes resultados** indicam que o Amália está a tornar-se fiável como assistente em português europeu.**

## 1 Introduction
By moving beyond machine translation-based datasets, ALBA offers a linguistically faithful and variety-aware framework that advances the assessment of LLM proficiency in linguistic-related tasks in pt-PT.

## **B.4 Emerging African Initiatives and Challenges**
- Ethical Considerations in Cross-lingual Information Access: While studies like Lucassen et al. (2023) highlight the benefits of online resources for marginalized communities, our analysis of the potential use of LLMs for accessing sensitive information in restrictive environments raises new ethical questions.

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
Neste relatório, “apresentamos um LLM que prioriza a língua portuguesa europeia e o seu contexto cultural”, lê-se no documento, q**ue refere que o Amália utiliza dados do arquivo.pt e dados pós-treino preparados especificamente para o português europeu.**

## Abstract
We showcase how these models have driven innovation and improvements in these specialized fields while also highlighting the challenges and opportunities in deploying MLLMs within diverse language communities and application scenarios. We listed the paper related in this survey and publicly available at a Github repository.111https://github.com/tjunlp-lab/Awesome-Multilingual-LLMs-Papers

## 1 Introduction
(2024); Norman et al. (2025), we propose a selection of eight linguistic dimensions to evaluate the linguistic quality of LLMs for European Portuguese (pt-PT): Language Variety, Culture-bound Semantics, Discourse Analysis, Word Plays, Syntax, Morphology, Lexicology, and Phonetics and Phonology (Figure 1).

## H.2 Software Stack: the Foundry
LM-Evaluation-Harness (eval-harness): Provides a unified framework for evaluating language models across diverse benchmarks. We extended the harness with Portuguese-specific tasks and used it for all pre- and post-training evaluations, ensuring standardized, reproducible benchmark results. 
- 
•

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
De acordo com o relatório técnico, em avaliação aprofundada de português europeu, **o Amália apresenta vantagens claras face a outros modelos abertos. **Nos exames nacionais portugueses (questões de resposta longa de português), o Amália** “obtém a melhor pontuação entre todos os modelos totalmente ‘open source’,** demonstrando uma boa compreensão de enunciados complexos **e produção de texto coerente, com gramática e registo adequados”.**

## References
- AMALIA: an open source large language model for european portuguese. In PROPOR, Salvador, Bahia, Brazil. Cited by: Table 3.
- PhonologyBench: evaluating phonological skills of large language models. External Links: 2404.02456, Link Cited by: §2, §5.3.
- Gemini 2.5: pushing the frontier with advanced reasoning, multimodality, long context, and next generation agentic capabilities. CoRR abs/2507.06261. External Links: Link, Document, 2507.06261 Cited by: §4.1, Table 3.

## 6.2 Direct Multilingual Tuning
To democratize MLLMs across languages, many studies directly extend the tuning of MLLMs to multilingual contexts.

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
Para mitigar esta limitação, “utilizámos exames nacionais PT-PT, criámos um ‘benchmark’ linguístico e traduzimos vários conjuntos de dados” com um modelo de tradução automática (MT) dedicado de alta qualidade. “A avaliação mostrou que o Amália supera todos os modelos de código aberto anteriores no PT-PT e muitos modelos ‘open-weight’ [que partilham os pesos (parâmetros treinados)]”, conclui o relatório técnico.

## References
- Towards multilingual LLM evaluation for european languages. CoRR abs/2410.08928. External Links: Link, Document, 2410.08928 Cited by: §1.
- Holmes: a benchmark to assess the linguistic competence of language models. External Links: 2404.18923, Link Cited by: §5.3, §5.3.
- SuperGLUE: a stickier benchmark for general-purpose language understanding systems. External Links: 1905.00537, Link Cited by: §2.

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

## Abstract
To address this, we introduce ALBA, a linguistically grounded benchmark designed from the ground up to assess LLM proficiency in linguistic-related tasks in pt-PT across eight linguistic dimensions, including Language Variety, Culture-bound Semantics, Discourse Analysis, Word Plays, Syntax, Morphology, Lexicology, and Phonetics and Phonology. ALBA is manually constructed by language experts and paired with an LLM-as-a-judge framework for scalable evaluation of pt-PT generated language.

## **5.1. Set up**
prove this benchmark with manual curation of the datasets (in particular, the test sets) and expand it with new ones. Additionally, developing new datasets from scratch may better reflect the language and the cultures latent within language variants (which go well beyond European and Brazilian ones). Evolving these in a leaderboard would help foster research in the Portuguese language.

## Abstract
As Large Language Models (LLMs) expand across multilingual domains, evaluating their performance in under-represented languages becomes increasingly important. European Portuguese (pt-PT) is particularly affected, as existing training data and benchmarks are mainly in Brazilian Portuguese (pt-BR).

