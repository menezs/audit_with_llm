## Abstract
We present Tucano 2, a fully open suite of large language models (LLMs) with 0.5-3.7 billion parameters, designed to address certain gaps in open-source development for Portuguese LLMs.

## 1 Overview
These initiatives exemplify a growing movement toward transparent, reproducible LLM research, in which models are accompanied by the artifacts needed for inspection, verification, and retraining. Nevertheless, such fully open efforts remain rare, particularly for low-resource languages, underscoring a critical gap—and an opportunity—for projects that prioritize openness and reproducibility.

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
Para mitigar esta limitação, “utilizámos exames nacionais PT-PT, criámos um ‘benchmark’ linguístico e traduzimos vários conjuntos de dados” com um modelo de tradução automática (MT) dedicado de alta qualidade. “A avaliação mostrou que o Amália supera todos os modelos de código aberto anteriores no PT-PT e muitos modelos ‘open-weight’ [que partilham os pesos (parâmetros treinados)]”, conclui o relatório técnico.

## 5.1 Baseline Language Models
We evaluate multilingual instruction-tuned LLMs with 7B–12B parameters, including fully open-source and open-weight models from major families (e.g., OLMo, Mistral, Gemma, Qwen, and LLaMA). Models were selected based on strong reported Portuguese and multilingual performance, public availability, and architectural diversity, while controlling for model scale to enable fair comparison.

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
O documento indica que o LLM foi treinado com estratégias de modelação de linguagem e ajuste de instruções. **“Um desafio fundamental no desenvolvimento deste modelo foi a falta de ‘benchmarks’ [referências] para monitorizar o progresso do desempenho do modelo”**, é apontado no relatório.

## Abstract
Experiments on a diverse set of models reveal performance variability across linguistic dimensions, highlighting the need for comprehensive, variety-sensitive benchmarks that support further development of tools in pt-PT111https://github.com/AMALIA-LLM/alba-benchmark.

ALBA: A European Portuguese Benchmark for 

Evaluating Language and Linguistic Dimensions in Generative LLMs

## References
- BRoverbs – measuring how much llms understand portuguese proverbs. External Links: 2509.08960, Link Cited by: §2.
- Apertus: democratizing open and compliant llms for global language environments. CoRR abs/2509.14233. External Links: Link, Document, 2509.14233 Cited by: Table 3.
- Language models are few-shot learners. In NeurIPS 2020, December 6-12, 2020, virtual, External Links: Link Cited by: §4.1.

## 1 Introduction
- 
•
We introduce ClassiCC-PT, a large web corpus in Portuguese with 120B tokens. We demonstrate that our dataset is competitive with other industry-grade corpora of the same size [Overwijk et al.,, 2022]. 
- 
•
We analyze how various data processing techniques and selection strategies influence the performance of large language models (LLMs) during continued pretraining. 
- 
•

## 1 Overview
We further assemble a diverse supervised fine-tuning (SFT) corpus covering coding, tool use, structured outputs, mathematical problem solving, and chain-of-thought reasoning, and release a novel dual-reasoning preference dataset to further power direct alignment efforts. Leveraging these resources, we train a family of Portuguese LLMs with parameter counts ranging from 0.5B to 3.5B, using pretraining and continual pretraining regimes.

## 1 Introduction
(2024); Norman et al. (2025), we propose a selection of eight linguistic dimensions to evaluate the linguistic quality of LLMs for European Portuguese (pt-PT): Language Variety, Culture-bound Semantics, Discourse Analysis, Word Plays, Syntax, Morphology, Lexicology, and Phonetics and Phonology (Figure 1).

## Abstract
Abstract. The performance of large language models (LLMs) is deeply influenced by the quality and composition of their training data. While much of the existing work has centered on English, there remains a gap in understanding how to construct effective training corpora for other languages. We explore scalable methods for building web-based corpora for LLMs. We apply them to build a new 120B token corpus in Portuguese that achieves competitive results to an industrial-grade corpus.

## 7.6 Toward Continual Pretraining
To bridge this capability gap, continual pretraining—adapting larger multilingual base models to Portuguese using our curated datasets—represents a promising direction for future work. This approach has been extensively explored in the Portuguese NLP literature (Pires_2023; almeida2024sabia2newgenerationportuguese; almeida2025buildinghighqualitydatasetsportuguese), though with varying degrees of success.

## 5.1 Motivation
To investigate this systematically, we analyze the widely used Portuguese evaluation suite developed by open-pt-llm-leaderboard, which includes nine benchmarks spanning exam-based question answering (ENEM, BLUEX, OAB), natural language inference (ASSIN2 RTE, FAQUAD NLI), semantic similarity (ASSIN2 STS), and classification (HateBR, PT Hate Speech, TweetSentBR). All benchmarks are implemented as generative tasks that require the model to produce free-form text responses.

## 1 Introduction
Second, due to the under-representation of pt-PT data, most models frequently default to pt-BR lexical, morphological, or syntactic patterns, producing outputs that lack pt-PT linguistic authenticity Piot et al. (2025); Lopes et al. (2024); Riley et al. (2023); González et al. (2026).

## Abstract
As Large Language Models (LLMs) expand across multilingual domains, evaluating their performance in under-represented languages becomes increasingly important. European Portuguese (pt-PT) is particularly affected, as existing training data and benchmarks are mainly in Brazilian Portuguese (pt-BR).

## References
- Nguyen et al., [2023] Nguyen, X.-P., Zhang, W., Li, X., Aljunied, M., Hu, Z., Shen, C., Chia, Y. K., Li, X., Wang, J., Tan, Q., et al. (2023). SeaLLMs: Large Language Models for Southeast Asia. arXiv preprint arXiv:2312.00738, pages 1–11.
- Nunes et al., [2023] Nunes, D., Primi, R., Pires, R., Lotufo, R., and Nogueira, R. (2023). Evaluating GPT-3.5 and GPT-4 Models on Brazilian University Admission Exams. arXiv preprint arXiv:2303.17003.

## References
- Gemma 2: improving open language models at a practical size. CoRR abs/2408.00118. External Links: Link, Document, 2408.00118 Cited by: Table 3.
- Advancing generative AI for portuguese with open decoder gervásio PT. CoRR abs/2402.18766. External Links: Link, Document, 2402.18766 Cited by: Table 3.
- Large language models lack understanding of character composition of words. External Links: 2405.11357, Link Cited by: §3.2.4, §5.3, §5.3.

## 9.4.1 Instruct Variants
However, Tucano2 models lag behind on Instruction Following (IFEval-PT) and Coding (HumanEval), where models such as Qwen3-4B (79.33 IF, 86.59 Code) maintain clear advantages. This gap reflects limitations in our data mixture. For instance, GigaVerbo-v2 SFT does not contain samples designed to ”benchmax” IFEval-style prompts, and has a limited volume of coding-specific training samples (4%).

## 9.2 MLLMs for Computer Science
ChatGPT and GPT-4 are advanced language models developed by OpenAI. They utilize Reinforcement Learning with Human Feedback (RLHF) to enhance their program synthesis capabilities. These models have demonstrated proficiency in code generation tasks, often surpassing human-level performance.

## Limitations and Future Work.
Looking ahead, we identify several high-impact opportunities. On the data side, developing more diverse and challenging SFT samples—especially for multi-step reasoning, structured output generation, and tool use—would further close the gap to frontier models. Expanding the volume and diversity of reasoning-focused training data, including both native Portuguese and carefully translated mathematical and scientific corpora, is critical for advancing reasoning capabilities.

