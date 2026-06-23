## **6 Conclusion**
We have released a truly MASSIVE multilingual dataset for NLU spanning 51 typologically diverse languages. Our hope is that MASSIVE will encourage many new innovations in massively multilingual NLU, other NLP tasks such as machine translation, and new linguistic analyses, such as with imperative morphologies. 

4284

## **2 Related Work**
This work focuses on the general multi-domain NLU task and builds off the SLURP (Bastianelli et al., 2020) benchmark dataset to extend to an unprecedented 50 new languages.

## **1 Introduction and Description**
We present MASSIVE ( _M_ ultilingual _A_ mazon _S_ LU Resource Package (SLURP) for _S_ lot filling, _I_ ntent classification, and _V_ irtual assistant _E_ valuation), a new 1M-example dataset composed of realistic, human-created virtual assistant utterance text spanning 51 languages, 60 intents, 55 slot types, and 18 domains.

## **Abstract**
We present the MASSIVE dataset— Multilingual Amazon Slu resource package (SLURP) for Slot-filling, Intent classification, and Virtual assistant Evaluation. MASSIVE contains 1M realistic, parallel, labeled virtual assistant utterances spanning 51 languages, 18 domains, 60 intents, and 55 slots. MASSIVE was created by tasking professional translators to localize the English-only SLURP dataset into 50 typologically diverse languages from 29 genera.

## **2 Related Work**
Table 1: Selected NLU benchmark datasets with number of languages, utterances per language, domain count, intent count, and slot count.

## 1 Introduction
(2024); Norman et al. (2025), we propose a selection of eight linguistic dimensions to evaluate the linguistic quality of LLMs for European Portuguese (pt-PT): Language Variety, Culture-bound Semantics, Discourse Analysis, Word Plays, Syntax, Morphology, Lexicology, and Phonetics and Phonology (Figure 1).

## I.4.1 Language Proportions per Stage
Table I.29 summarizes the language distribution across all three training stages. Throughout the training run, we maintain Portuguese as the majority language (63% overall), with the proportion increasing in the final stage to emphasize high-quality native content.

## 7.6 Toward Continual Pretraining
To bridge this capability gap, continual pretraining—adapting larger multilingual base models to Portuguese using our curated datasets—represents a promising direction for future work. This approach has been extensively explored in the Portuguese NLP literature (Pires_2023; almeida2024sabia2newgenerationportuguese; almeida2025buildinghighqualitydatasetsportuguese), though with varying degrees of success.

## 2 Related Work
In our previous work with Tucano, we presented a detailed timeline of large language model development in Portuguese (correa2025tucanoadvancingneuraltext), highlighting key milestones and models that have advanced NLP in the language up to 2024.111A timeline of releases and publications is available in github.com/Nkluge-correa/Tucano/blob/main/img/timeline.pdf. In 2025, substantial progress was made in both Portuguese-specific and multilingual language model development.

## 8.1 Motivation
Continual pretraining offers a pragmatic alternative: by adapting strong multilingual base models to the target domain, one can leverage the rich representations already learned during large-scale pretraining while focusing adaptation effort on Portuguese (ke2023continualpretraininglanguagemodels).

## **3.4 Word Order**
In MASSIVE, 39 languages are subject-initial (24 SVO and 15 SOV), while only three are verb-initial (VSO specifically). No object-initial languages are represented. Five languages are marked in WALS as having no preferred word order, and four do not have any word order data at all.

## **4.4. Machine-translated tasks**
> 8Portuguese native speakers and fluent in English. 

28 

|**Hyper-parameter**|**Value**|**5.2.**<br>**Results**|
|---|---|---|
|r<br>alpha<br>dropout<br>batch size<br>learningrate<br>weight decay|8<br>32<br>0_._05<br>8<br>2_×_10_−_5<br>0_._05|The fne-tuning r<br>these models a<br>regarding these<br>Comparing th<br>variants (pt-PT <br>pt-BRvarianta|

## Abstract
We show that adapting a model to the target language leads to performance improvements, reinforcing the importance of high-quality, language-specific data. While our case study focuses on Portuguese, our methods are applicable to other languages, offering insights for multilingual LLM development.

## **2. Related Work**
1] The particular case of Portuguese is a paradigmatic example, with only a few tasks being available for this purpose (Fonseca et al., 2016; Real et al., 2020; Santos et al., 2006; Freitas et al., 2010).

## 2.4 Continued Pretraining
This approach has gained popularity, being employed in specializing models in code [Roziere et al.,, 2023], medicine [Labrak et al.,, 2024; Chen et al.,, 2023] and law [Colombo et al.,, 2024; Wu et al.,, 2023].

Such specialization also occurs at language level. In special in the Portuguese context, Sabiá [Pires et al.,, 2023] showed that is possible to have considerable gains with a fraction of the computational resources using such strategy.

## 7.4 Training Recipe
Throughout all stages, we maintain a Portuguese-dominant mixture (63% overall) and supplement with high-quality English educational content (FineWeb-Edu (penedo2024finewebdatasetsdecantingweb), FineMath), synthetic data (Cosmopedia-v2 (allal2024cosmopedia), GigaVerbo-v2 Synth), and reasoning-focused datasets (OpenScience, Big Reasoning Traces, Math Meta Reasoning Filtered). The total training volume is approximately 408 billion tokens, distributed across 195,000 optimization steps.

## **1 Introduction and Description**
MASSIVE was created by localizing the SLURP NLU dataset (created only in English) in a parallel manner. SLURP is described further in Section 2, linguistic analyses of the dataset in Section 3, and the localization process in Section 4.3. Results for Massively Multilingual NLU (MMNLU) modeling, in which a single model can perform NLU on any of the incoming languages, are given in Section 5.

## **E A summary of model performance on language characteristics**
|Norwegian|nb-NO|nor|nob|Indo-European|Germanic|Latin|SVO|binary|number neutral|neither|absent|normal imperative and negative|
|Persian|fa-IR|prs|pes|Indo-European|Indo-Iranian|Arabic|SOV|binary|singular only|maximal|absent|normal imperative and negative|
|Polish|pl-PL|pol|pol|Indo-European|Slavic|Latin|SVO|binary|singular and plural|neither|-|normal imperative and negative|
|Portuguese|pt-PT|por|por|Indo-European|Romance|Latin|SVO|binary|singular only|neither|-|special imperative|

## IFEval-PT.
We manually translate and adapt 300 samples from the IFEval dataset (zhou2023instructionfollowingevaluationlargelanguage) into Portuguese, preserving multi-instruction complexity. The benchmark assesses whether models adhere to explicit formatting and content instructions (e.g., “write at least 6 paragraphs with a title in all caps”). We report both strict and loose accuracy at the prompt and instruction levels.

## 1 Introduction
Multilingual initiatives such as mC4 [Xue,, 2020], BLOOM [Le Scao et al.,, 2023], MADLAD [Kudugunta et al.,, 2024], and CulturaX [Nguyen et al.,, 2024] have attempted to bridge this gap. However, their aim to support over a hundred languages simultaneously often results in limited per-language representation [Le Scao et al.,, 2023] and inconsistent data quality across languages [Kreutzer et al.,, 2022].

