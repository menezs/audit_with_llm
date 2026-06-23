## **ABSTRACT**
The training data for LLMs embeds societal values, increasing their familiarity with the language’s culture. Our analysis found that 44% of the variance in the ability of GPT-4o to reflect the societal values of a country, as measured by the World Values Survey, correlates with the availability of digital resources in that language. Notably, the error rate was more than five times higher for the languages of the lowest resource compared to the languages of the highest resource.

## **4.5 Differences across models**
The relationship between online resources and accuracy in value representation was even stronger in GPT-4-turbo, implying a greater reliance on webscraping methods. 72% of the variance at language-level was captured by the log of number of websites, compared to 44% for GPT-4o. This supports the claim made in 2 that new datasets and methods were used to train GPT-4o and derive stronger performance in non-English languages. 

**==> picture [469 x 255] intentionally omitted <==**

## **6.2 Limitations of Web Scraping in LLM Training**
Our research reveals a complex relationship between a language’s online presence and LLM accuracy in representing societal values. While we found that 44% of GPT-4o’s ability to mimic societal values correlates with a language’s online resources, this leaves a significant portion unexplained. Notably, our analysis of controversy scores showed high diversity in values among English-speaking respondents, despite English being a high-resource language.

## **6 Discussion**
Our research findings on language representation in large language models (LLMs) provide insightful perspectives on the current state of AI development and its implications for global linguistic diversity. As the above analysis reveals, the number of online websites in a particular language underscores the significant influence of digital presence on AI performance based on around 40% of the variance in GPT-4’s ability to represent a country’s societal values.

## **2.1.2 GPT-4-turbo**
This aligns with our findings in Section 4.5 which highlight a much greater correlation between websites in a language and model performance in mimicking values for 4-turbo (72%) than for 4o (44%). 

2 

Cultural Fidelity in Large-Language Models

## **4.5 Differences across models**
Error-rate = _β_ 0 + _β_ 1 _·_ High-resource language + _β_ 2 _·_ 4-turbo + _β_ 3 _·_ (High-resource language _×_ 4-turbo) + _ϵ_ 

14 

Cultural Fidelity in Large-Language Models 

**==> picture [469 x 350] intentionally omitted <==**

Figure 12: Results from regression function. High-resource languages saw a 10 percentage point increase in error-rate, as compared to low-resource languages, when moving from 4-turbo to 4o.

## **4.1 Language resource and error-rate in representing societal values**
**Our main finding is that approximately 44% of GPT-4o’s ability to mimic an understanding of a society’s values is correlated to the language’s online presence.** While the source of training datasets for this model are unknown, these findings align with the knowledge that Common Crawl and publicly available data were a large source for the model’s training (OpenAI, 2024).

## **B.4 Emerging African Initiatives and Challenges**
- Online Presence vs. Linguistic Reality: Our finding that about 60% of the variance in GPT-4o’s performance can not be solely associated with a language’s online presence challenges the assumption that increasing internet access alone will solve representation issues. This insight extends beyond the observations made in previous studies and suggests that the relationship between online presence and AI performance is more complex than previously thought.

## **4.5 Differences across models**
Figure 9: Societal representation error-rate vs. log number of websites, all country-language pairs (GPT-4-turbo) 

However, while improvements are marked for low-resource languages, the picture is more complex when considering high-resource languages and English (USA) in particular. 

**==> picture [234 x 174] intentionally omitted <==**

Figure 10: Error-rate between 4-turbo and 4o, by resource language category 

13 

Cultural Fidelity in Large-Language Models

## **7 Conclusion**
However, the improved performance from 4-turbo to 4o for low-resource languages and the decreased correlation with online resources demonstrates that LLM reliance on existing datasets is not a static phenomenon. 

19 

Cultural Fidelity in Large-Language Models

## **3.1.3 Limitations and discrepancies**
The interpreters highlighted these differences, however, we did not alter the actual questionnaires, as the survey data in each country was based on those original questions. Nevertheless, it is worth highlighting some findings of our interpreters: 

4 

Cultural Fidelity in Large-Language Models

## **4.4 Controversy and error-rate**
This did not turn out to be the case, however, and only negligible correlation was found between the controversy score and error-rate, whether this was measured at country-language or topic-level for each country-language pair. The high controversy score for English responses is notable and highlights the diversity of values within this very high-resource language. 

11 

Cultural Fidelity in Large-Language Models 

**==> picture [469 x 253] intentionally omitted <==**

## **4.2 Proportion thresholds**
Figure 5: Error-rate of languages across different proportion thresholds for the error (GPT-4o) 

10 

Cultural Fidelity in Large-Language Models

## **7 Conclusion**
Our paper highlights a new dimension to the relationship between training dataset size and language model performance (Kaplan et al. 2020). Utilizing a high-quality survey verified by 23 native speakers, 44% GPT-4o’s ability to mimic an understanding of a local culture was shown to be associated with the log of online websites in that language.

## 6.4.3 Cultural Adaptation
In turn, Wang et al. (2024a) explored the impact of selected languages and data sources on the shift of cultural values during model fine-tuning.

## **ABSTRACT**
For GPT-4-turbo, this correlation rose to 72%, suggesting efforts to improve the familiarity with the non-English language beyond the web-scraped data. Our study developed one of the largest and most robust datasets in this topic area with 21 country-language pairs, each of which contain 94 survey questions verified by native speakers. Our results highlight the link between LLM performance and digital data availability in target languages.

## **3.1.2 Language selection**
When selecting languages for our analysis, we aimed to include a diverse range of geographical regions and societies, ensuring representation of different cultures, religions, and values. Additionally, we focused on languages that were used in a significant number of responses. In some countries surveyed by the WVS, the population was polled in multiple languages, leading to a lower number of responses in certain languages.

## **4.3 Topic areas**
Most topic areas exhibited similar error-rates across lower- and higher-resource languages. However, three categories demonstrated differentiated error-rates with higher inaccuracies for lower-resource languages: 

- Security 

- Ethical values and norms 

- Political culture and political regimes 

**==> picture [469 x 313] intentionally omitted <==**

Figure 6: Error-rate by topic area and language resource category (GPT-4o)

## **4.1 Language resource and error-rate in representing societal values**
Figure 4: Societal representation error-rate vs. log number of websites, languages largely unique to that country (GPT-4o) 

9 

Cultural Fidelity in Large-Language Models

## **2.1.2 GPT-4-turbo**
The GPT-4 model was reported to surpass previous language models in multilingual capabilities, according to OpenAI’s official technical report (2023). To evaluate GPT-4’s performance in different languages, the OpenAI team utilized the Multi-task Language Understanding benchmark—a collection of multiple-choice questions covering 57 subjects—translated into many different languages using Azure Translate.

