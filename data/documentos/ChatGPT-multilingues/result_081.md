## 10.4 Towards Efficient and Sustainable MLLMs
Research should prioritize developing more efficient training algorithms, including techniques like sparse training, pruning, and quantization, as well as exploring lightweight model architectures and model compression methods such as knowledge distillation. Furthermore, investigating hardware acceleration strategies, including specialized hardware and distributed training, can significantly reduce computational costs.

## 10.4 Towards Efficient and Sustainable MLLMs
Future research should focus on developing more efficient training algorithms, exploring model compression techniques, and investigating hardware acceleration strategies to make MLLMs more accessible and computationally sustainable. This includes exploring lightweight architectures, knowledge distillation methods, and distributed training strategies to reduce computational costs while maintaining performance.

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

## **2. Related Work**
Low-ranked adaptations (LoRA) reduce the number of training parameters, alleviating storage requirements for language models adapted to specific tasks while outperforming other fine-tuning techniques. For that, pre-trained model weights are frozen, and two additional weight matrices are used to adapt the model to the downstream task.

## 1 Overview
In Portuguese, for example, although recent years have seen growing interest in language-specific modeling (silva2025evaluationaiethicstools; Cruz-Castaneda_Amadeus_2025), only a small number of models have been developed and released in a fully open manner. Most high-performing systems remain closed-source or provide limited transparency regarding data, training procedures, and evaluation (abonizio2025sabia3technicalreport; gaia-gemma-3-4b-2025; jurema_7b_2025).

## Contents
- H Infrastructure: Details and Scalability
- I Pretraining: Details
- J Continual Pretraining: Details
- K Instruct-Completion Quality Annotators: Details
- L Post-training: Details

## 5.1 Motivation
Evaluations guide LLM development by revealing model capabilities and learning progress (fourrier2025_the_llm_evaluation_guidebook). However, not all benchmarks provide equally reliable signals, particularly during pretraining. In our previous work with Tucano (correa2025tucanoadvancingneuraltext), we observed that certain Portuguese benchmarks exhibited minimal improvement as models were trained on more data, raising questions about their effectiveness for tracking pretraining progress.

## **5.1. Set up**
Table 3 also includes the results obtained by finetuning the multilingual XLM-RoBERTa-XL[9] model (Conneau et al., 2020) following the same LoRA approach. XLM-RoBERTa-XL is significantly larger (3.5B parameters) than Albertina 1.5B. Even so, we note the benefits of using monolingual models when comparing such results with our Albertina 1.5B LoRA models. In fact, we observe improvements in Albertina 1.5B LoRA models for all tasks and in both Portuguese variants. In some cases, improvements are significant.

## 1 Overview
Our models achieve strong gains over prior open Portuguese baselines and outperform similarly sized multilingual models across multiple Portuguese benchmarks. Finally, we release a comprehensive evaluation harness for Portuguese that supports assessment at both early and late training stages, including long-context settings.

In summary, our main contributions are:

## 7.6 Toward Continual Pretraining
While our pretraining recipe has yielded substantial improvements—particularly on the Easy Set evaluations—it also highlights a clear limitation: certain capabilities of interest for Portuguese LLMs (e.g., advanced reasoning, exam-based question answering) do not emerge unless the model is trained on substantially larger volumes of high-quality data. As demonstrated in Section 5, benchmarks in the Hard Set require 660B–1T+ tokens before showing meaningful signals (for a 3B parameter model).

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
Para mitigar esta limitação, “utilizámos exames nacionais PT-PT, criámos um ‘benchmark’ linguístico e traduzimos vários conjuntos de dados” com um modelo de tradução automática (MT) dedicado de alta qualidade. “A avaliação mostrou que o Amália supera todos os modelos de código aberto anteriores no PT-PT e muitos modelos ‘open-weight’ [que partilham os pesos (parâmetros treinados)]”, conclui o relatório técnico.

## O modelo de IA mália tem melhor desempenho em português europeu face a outros modelos abertos, de acordo com o relatório técnico da equipa de investimento e desenvolvimento.
O documento indica que o LLM foi treinado com estratégias de modelação de linguagem e ajuste de instruções. **“Um desafio fundamental no desenvolvimento deste modelo foi a falta de ‘benchmarks’ [referências] para monitorizar o progresso do desempenho do modelo”**, é apontado no relatório.

## 5.2 Overall Results
Overall, fully open models achieve lower scores. OLMo-2 performs poorly due to its monolingual (English-only) training. Multilingual models such as Euro-LLM and Apertus-8B perform better, but still lag behind the strongest open-weight models. AMALIA, tailored for European Portuguese (pt-PT), achieves the strongest results among fully open models, even outperforming the larger Gemma 3-12B in culturally bound semantics and lexicology, highlighting the benefits of language-specific specialization.

## 7.6 Toward Continual Pretraining
To bridge this capability gap, continual pretraining—adapting larger multilingual base models to Portuguese using our curated datasets—represents a promising direction for future work. This approach has been extensively explored in the Portuguese NLP literature (Pires_2023; almeida2024sabia2newgenerationportuguese; almeida2025buildinghighqualitydatasetsportuguese), though with varying degrees of success.

## 1 Introduction
- 
•
We introduce ClassiCC-PT, a large web corpus in Portuguese with 120B tokens. We demonstrate that our dataset is competitive with other industry-grade corpora of the same size [Overwijk et al.,, 2022]. 
- 
•
We analyze how various data processing techniques and selection strategies influence the performance of large language models (LLMs) during continued pretraining. 
- 
•

## 6.1 Basic Tuning Strategies
Here we introduce foundational tuning techniques for adapting the general capabilities of MLLMs to specific objectives. These techniques also serve as the basis for multilingual tuning. They are: instruction tuning, preference tuning, and continual pre-training.

## 1 Overview
Portuguese evaluation suite. Benchmarks covering early- and late-stage training, including long-context evaluation. 
- 
• 
Fully open release. All datasets, models, training recipes, and evaluation code are publicly released under permissive licenses.

## 5.1 Baseline Language Models
We evaluate multilingual instruction-tuned LLMs with 7B–12B parameters, including fully open-source and open-weight models from major families (e.g., OLMo, Mistral, Gemma, Qwen, and LLaMA). Models were selected based on strong reported Portuguese and multilingual performance, public availability, and architectural diversity, while controlling for model scale to enable fair comparison.

## 1 Introduction
European Portuguese (pt-PT) exemplifies this issue, as data is overwhelmingly dominated by Brazilian Portuguese (pt-BR), leading to systematic biases in which pt-PT is frequently conflated with pt-BR during both training and evaluation. As a result, various assessments provide only a partial, and often misleading, picture of LLM capabilities for the pt-PT variety.

## 5.3 Portuguese Suite Construction
Motivated by these findings, we construct an improved Portuguese evaluation suite by integrating tasks from the LM-Evaluation-Harness (eval-harness) that have demonstrated reliable pretraining signals in prior work (Corr_a_2025). Unlike the generative-task-only design of open-pt-llm-leaderboard suite, we employ log-likelihood evaluations in two formats:

