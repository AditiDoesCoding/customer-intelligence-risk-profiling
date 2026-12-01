# Presentation Speaker Notes
## Customer Intelligence & Risk Profiling Platform for Banking Analytics
### Slide-by-Slide Speaking Guide

---

## Slide 1 — Title Slide
> *"Good morning/afternoon, sir. My project is Customer Intelligence and Risk Profiling Platform for Banking Analytics. This is my final year project for B.Sc. Computer Science Honours at MIT-WPU."*

---

## Slide 2 — Problem Statement
> *"The problem is simple: banks run telephone marketing campaigns to sell term deposits, but they call customers randomly. This wastes call-center resources and annoys customers who are not interested. Our goal is to identify which customers are most likely to subscribe BEFORE calling them, so the bank can shift from random outreach to targeted, data-driven marketing."*

---

## Slide 3 — Business Relevance
> *"Every wasted call costs money — salary, phone charges, opportunity cost. And repeated unwanted calls damage the bank's relationship with customers. If we can predict who is likely to say yes, the bank saves money AND customers have a better experience. This project combines customer analytics with machine learning to solve this real business problem."*

---

## Slide 4 — Objectives & Scope
> *"We have five main objectives: First, analyze customer demographics and financial profiles. Second, identify patterns that distinguish subscribers. Third, build and compare four classification models. Fourth, explain the model's decisions using SHAP and LIME. And fifth, provide actionable marketing recommendations with a Power BI dashboard. Importantly, this is NOT a fraud detection, churn prediction, or credit risk project — it is specifically about campaign targeting."*

---

## Slide 5 — Dataset Overview
> *"Our dataset is bank.csv from a real Portuguese retail bank. It has 11,162 customer interaction records with 16 input features covering demographics, finances, and campaign history, plus one binary target: did the customer subscribe to a term deposit or not. The target is well-balanced — 47.4% said yes, 52.6% said no. There are zero missing values and zero duplicates."*

> *"Because the classes are nearly 50-50, we evaluated SMOTE and deliberately decided not to apply it — SMOTE is designed for severe imbalance like 5% versus 95%."*

---

## Slide 6 — Data Preprocessing
> *"For preprocessing, we did three key things. First, we treated 'unknown' values as informative categories rather than missing data — for example, poutcome equals unknown simply means the customer was never contacted before, which is useful information.*

> *Second, we engineered a new feature called was_previously_contacted from the pdays column.*

> *Third — and this is critical — we removed call duration from the model features because it creates data leakage. Duration is only known after the call ends, but the bank needs to decide who to call before dialing. Including it would artificially inflate metrics while being useless in practice.*

> *After encoding, we had 34 numerical features ready for modeling."*

---

## Slide 7 — Customer Insights (EDA)
> *"Our exploratory analysis revealed an interesting U-curve in age: young people under 35 and seniors over 71 subscribe at much higher rates than middle-aged customers. Elderly customers had an 80.6% subscription rate. By profession, students subscribe at 74.7% and retirees at 66.3%, while blue-collar workers are at only 36.4%.*

> *Financially, subscribers have 41% higher average balance — 1,804 euros versus 1,280. And debt is a strong negative signal: customers with no loans subscribe at 57.2%, but those with both housing and personal loans are at only 29.8%."*

---

## Slide 8 — Campaign Insights (EDA)
> *"On the campaign side, we found three important patterns. First, after 4 phone calls, conversion drops sharply — calling someone a fifth or sixth time rarely helps.*

> *Second, there's a seasonal paradox: May had the most outbound calls — over 2,800 — but the worst conversion at only 39.8%. Meanwhile March, September, and October had 80-86% conversion on much smaller volumes.*

> *Third, and this is the most powerful signal in the entire dataset: customers who previously subscribed in a past campaign convert at 91.3% in the current campaign. Prior success is the single strongest predictor."*

---

## Slide 9 — Methodology
> *"Our end-to-end pipeline starts with the raw dataset, goes through cleaning and feature engineering, then exploratory analysis. We split the data 80/20 stratified, trained four models in order of complexity, evaluated them using multiple metrics, applied SHAP and LIME for explainability, and delivered business recommendations with a dashboard specification."*

---

## Slide 10 — Model Comparison
> *"Here are our actual verified results on the held-out test set of 2,233 records. Logistic Regression provides our linear baseline. Decision Tree has very high precision — 82% — but very low recall, meaning it's conservative and misses most subscribers. Random Forest improves overall through ensemble bagging.*

> *XGBoost achieves the best results on both F1-score — 0.6974 — and ROC-AUC — 0.7898. We selected XGBoost as our champion model based on these results.*

> *We use F1-Score as the primary metric because it balances precision and recall — in banking, both wasting calls and missing subscribers have real costs."*

---

## Slide 11 — Evaluation Metrics Explained
> *"Let me explain the metrics briefly. Accuracy is the overall correct percentage — 73.9% for XGBoost. But accuracy alone is not enough.*

> *Precision answers: when our model says Yes, how often is it right? 77.2% means about 77 out of 100 predicted subscribers actually subscribe — so 23 wasted calls per hundred.*

> *Recall answers: of all actual subscribers, how many did we find? 63.6% means we catch about 64 out of 100 real subscribers.*

> *F1-Score is the harmonic mean of Precision and Recall — a single number that balances both. ROC-AUC measures ranking quality: 0.79 means the model ranks a random subscriber above a random non-subscriber 79% of the time."*

---

## Slide 12 — SHAP & LIME
> *"To make the XGBoost model interpretable, we applied two explainability techniques.*

> *SHAP uses game theory to calculate each feature's contribution across all predictions. The top five global drivers are: month of contact, prior campaign success, contact channel, day, and account balance.*

> *LIME explains individual predictions. For a specific customer, it shows which personal factors pushed the model toward Yes or No — like their balance, loan status, and contact channel.*

> *The key distinction: SHAP is for bank executives making portfolio-level strategy. LIME is for call-center agents understanding individual customers."*

---

## Slide 13 — Business Recommendations
> *"Based on our analysis, we recommend seven actionable rules:*

> *First, always re-target past campaign successes — they have a 91.3% conversion rate. Second, cap outreach at 4 contacts per customer. Third, shift marketing budget from May to March, September, and October. Fourth, prioritize retirees and students with tailored offerings. Fifth, focus on high-balance, debt-free customers. Sixth, use cellular channels over unknown contacts. And seventh, use the XGBoost model to score and rank customers before each campaign wave."*

---

## Slide 14 — Power BI Dashboard
> *"We designed a four-page Power BI dashboard. Page 1 shows the customer demographic overview. Page 2 analyzes subscription rates across different customer segments. Page 3 covers campaign dynamics — monthly patterns and contact frequency. Page 4 presents the model comparison, SHAP feature importance, and target segment priorities.*

> *All four data sources are prepared as clean CSV files with business-friendly column names."*

---

## Slide 15 — Limitations & Future Work
> *"We acknowledge three main limitations: the data is from a single Portuguese bank so results may not generalize, the dataset has no deposit amounts so we cannot calculate exact financial ROI, and it covers only term deposits.*

> *For future work, we would integrate real-time scoring into the bank's CRM, add cost-benefit analysis, extend to multi-product recommendations, and validate with A/B testing."*

---

## Slide 16 — Conclusion
> *"In summary: we analyzed 11,162 records from a real bank campaign, identified clear customer and campaign patterns, built four classification models with XGBoost performing best at F1 0.70 and AUC 0.79, used SHAP and LIME for explainability, and delivered actionable targeting recommendations.*

> *The key takeaway: data-driven targeting replaces random calling — better results, lower costs for the bank.*

> *Thank you. I'm happy to answer any questions."*
