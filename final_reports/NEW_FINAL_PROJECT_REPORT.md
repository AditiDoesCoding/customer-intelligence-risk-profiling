# Customer Intelligence & Risk Profiling Platform for Banking Analytics
## Final Year Academic Project Report — LCA3 End-Term Examination

---

**Candidate Name:** Anuja  
**Degree:** Bachelor of Science in Computer Science (Honours) [B.Sc. CS (Hons)]  
**Department:** School of Computer Science and Engineering  
**Institution:** MIT-World Peace University (MIT-WPU), Pune, Maharashtra, India  
**Academic Year:** 2025–2026  
**Course Code & Examination:** LCA3 (End-Term Project Assessment)  
**Project Domain:** Business Analytics, Customer Intelligence & Machine Learning  
**Target Prediction Variable:** Term Deposit Subscription (`deposit`: `yes` / `no`)  
**Dataset Architecture:** Portuguese Retail Bank Marketing Dataset (11,162 Records × 16 Raw Attributes, 34 Engineered Features)  
**Document Status:** Final Verified Submission  

---

## Table of Contents
1. [Executive Summary & Abstract](#1-executive-summary--abstract)
2. [Introduction & Industry Background](#2-introduction--industry-background)
3. [Business Problem Statement & Strategic Relevance](#3-business-problem-statement--strategic-relevance)
4. [Aim, Objectives, Research Questions & Scope](#4-aim-objectives-research-questions--scope)
5. [Dataset Provenance, Taxonomy & Ethical Context](#5-dataset-provenance-taxonomy--ethical-context)
6. [Data Quality Assessment & Hygiene Audit](#6-data-quality-assessment--hygiene-audit)
7. [Target Distribution & Data Leakage Prevention](#7-target-distribution--data-leakage-prevention)
8. [Data Preprocessing & Feature Engineering](#8-data-preprocessing--feature-engineering)
9. [Exploratory Data Analysis: Customer Demographic Profiling](#9-exploratory-data-analysis-customer-demographic-profiling)
10. [Exploratory Data Analysis: Campaign Operations & Seasonality](#10-exploratory-data-analysis-campaign-operations--seasonality)
11. [Methodology & End-to-End System Architecture](#11-methodology--end-to-end-system-architecture)
12. [Predictive Model Development & Comparative Benchmarking](#12-predictive-model-development--comparative-benchmarking)
13. [Detailed Evaluation Metrics & Confusion Matrix Analysis](#13-detailed-evaluation-metrics--confusion-matrix-analysis)
14. [Global Model Interpretability: Empirical SHAP Attribution](#14-global-model-interpretability-empirical-shap-attribution)
15. [Local Model Explainability: LIME Case Studies](#15-local-model-explainability-lime-case-studies)
16. [Strategic Business Translation & Operational Recommendations](#16-strategic-business-translation--operational-recommendations)
17. [Interactive Power BI Executive Dashboard](#17-interactive-power-bi-executive-dashboard)
18. [Project Limitations, Ethical Considerations & Governance](#18-project-limitations-ethical-considerations--governance)
19. [Project Conclusion & Key Takeaways](#19-project-conclusion--key-takeaways)
20. [Academic References](#20-academic-references)
21. [Appendix: Project Audit & Technical Runbook](#21-appendix-project-audit--technical-runbook)

---

## 1. Executive Summary & Abstract

Retail commercial banks allocate substantial annual operating expenditures to direct outbound telemarketing campaigns designed to secure fixed-term deposit subscriptions. Fixed-term deposits represent critical, low-cost, and predictable balance-sheet liabilities required to satisfy regulatory liquidity coverage ratios and fund long-term loan origination. However, conventional telemarketing operations frequently rely on indiscriminate mass dialing or rudimentary demographic filters. This legacy approach induces severe customer contact fatigue, brand friction, sub-optimal conversion yields, and escalating call-center operational expenditures.

This project delivers an end-to-end **Customer Intelligence & Risk Profiling Platform for Banking Analytics**, developed upon a real-world Portuguese commercial banking telemarketing dataset comprising 11,162 customer interaction records across 16 raw attributes. The core analytical objective is to bridge rigorous statistical customer profiling with explainable machine learning lead scoring, allowing bank campaign managers to prioritize high-propensity leads and eliminate non-productive contacts before initiating calls.

A systematic data hygiene audit established that the target class is well-balanced, comprising 47.38% subscribers (`yes`: 5,289) and 52.62% non-subscribers (`no`: 5,873). Consequently, Synthetic Minority Over-sampling Technique (SMOTE) was formally evaluated and deliberately rejected, preventing the introduction of synthetic noise and artificial decision boundary distortions. Crucially, call duration (`duration`)—despite exhibiting a high bivariate correlation with subscription ($r = 0.45$)—was strictly quarantined to exploratory analysis and completely eliminated from predictive feature pipelines to prevent fatal post-contact target leakage.

Four distinct classifier architectures were benchmarked on a stratified 80/20 train-test partition (8,929 training records; 2,233 test records; 34 engineered features):
1. **Logistic Regression** (Linear baseline; L2 penalty): Accuracy = 0.6776, Precision = 0.6886, Recall = 0.5832, F1-Score = 0.6315, ROC-AUC = 0.7313
2. **Decision Tree Classifier** (Interpretable tree; max depth 5): Accuracy = 0.6686, Precision = 0.8206, Recall = 0.3847, F1-Score = 0.5238, ROC-AUC = 0.7323
3. **Random Forest Classifier** (Ensemble bagging; 100 trees): Accuracy = 0.7147, Precision = 0.7539, Recall = 0.5907, F1-Score = 0.6624, ROC-AUC = 0.7770
4. **Extreme Gradient Boosting (XGBoost)** (Sequential gradient boosting; 200 estimators): **Accuracy = 0.7385, Precision = 0.7718, Recall = 0.6361, F1-Score = 0.6974, ROC-AUC = 0.7898**

XGBoost achieved superior performance across both classification balance (champion F1-Score of 0.6974) and ranking discrimination (champion ROC-AUC of 0.7898). Model decisions were made transparent using TreeSHAP for global feature attribution and LIME for local, case-level customer explanations. Business synthesis translates model outputs into a 3-tier customer targeting matrix, establishes a strict operational cap of 3 to 4 contacts per campaign cycle, rectifies seasonal campaign misallocation (shifting budget away from low-yield peak-volume periods in May toward high-yield autumn/spring windows), and implements an interactive four-page Power BI executive dashboard for executive deployment.

---

## 2. Introduction & Industry Background

Direct marketing telemarketing remains a pivotal channel for retail banks seeking to expand deposit liability portfolios. Fixed-term deposits are financial contracts in which a retail client agrees to lock a designated monetary capital sum with the financial institution for a pre-determined duration in exchange for a fixed interest rate yield. In retail banking treasury management, term deposits represent stable funding sources under Basel III liquidity requirements (specifically the Liquidity Coverage Ratio and Net Stable Funding Ratio), mitigating the risk of sudden retail deposit runs.

Historically, telemarketing departments executed mass outbound calling campaigns. Call centers were provided with broad lists of existing checking account holders, and agents dialed customers in sequence. This untargeted paradigm creates multiple commercial vulnerabilities:
1. **Direct Labor and Telephony Costs:** Outbound telemarketing agents represent a fixed operational overhead. Average call durations range from 3 to 10 minutes. Dialing uninterested customers exhausts call-center capacity on zero-yield interactions.
2. **Customer Relationship Degradation:** In an era of digital banking, unsolicited telephone interruptions generate negative brand sentiment, alienating affluent clients and driving account abandonment.
3. **Regulatory and Operational Scrutiny:** Telecommunications regulations and consumer privacy standards increasingly restrict aggressive unsolicited outreach.

Modern banking institutions require algorithmic decision support systems that estimate an individual customer's subscription propensity prior to dialing. By scoring prospective leads on historical interactions, demographic indicators, and debt obligations, banks can execute precision telemarketing—calling fewer clients, achieving higher conversion yields, and minimizing customer friction.

---

## 3. Business Problem Statement & Strategic Relevance

### 3.1 Formal Problem Statement
> *"Retail banks possess vast quantities of customer demographic profiles, financial balance sheets, and historical marketing interaction data, yet lack pre-contact predictive intelligence to identify which customers are genuinely receptive to fixed-term deposit offerings. Unsolicited outbound calling across unfiltered cohorts wastes operational call-center capacity, alienates viable clients through over-contact, and produces sub-optimal conversion rates. The objective of this project is to analyze behavioral and campaign touchpoint patterns, eliminate post-contact data leakage, train an explainable predictive model, and deliver an enterprise-grade business intelligence dashboard enabling strategic, data-driven campaign lead generation."*

### 3.2 Strategic & Financial Relevance
- **Resource Optimization:** In telemarketing operations, agent time is the primary constrained asset. By filtering out cohorts with less than 20% empirical conversion likelihood, call centers reduce operational overhead while maintaining total subscription volume.
- **Precision Lead Tiering:** Sales forces operate most effectively when presented with ranked leads accompanied by explanatory drivers (e.g., liquidity surplus, retirement status, or favorable seasonal timing).
- **Executive Transparency:** Bank governance frameworks mandate that automated predictive engines must not operate as impenetrable "black boxes." Explainability tools (SHAP and LIME) are necessary to satisfy audit, model validation, and fair-lending requirements.

---

## 4. Aim, Objectives, Research Questions & Scope

### 4.1 Project Aim
To develop, validate, and deploy an explainable Customer Intelligence and Risk Profiling Platform that identifies high-propensity term deposit subscribers, uncovers operational campaign friction points, and delivers actionable business strategy through interactive dashboard reporting.

### 4.2 Specific Measurable Objectives
1. **Data Hygiene & Baseline Audit:** Conduct comprehensive descriptive audits on 11,162 customer records, evaluating null values, unrecorded categories, duplicate observations, and distribution outliers.
2. **Leakage Containment & Target Audit:** Empirically assess class imbalance to evaluate the necessity of SMOTE, and quarantine call duration (`duration`) to prevent target leakage.
3. **Exploratory Customer & Campaign Profiling:** Uncover empirical subscription dynamics across customer demographics (age, occupation, education, marital status), debt commitments (housing and personal loans), and operational campaign attributes (month, frequency, prior touchpoints).
4. **Multi-Model Benchmark & Champion Selection:** Train, evaluate, and benchmark four distinct supervised classification algorithms (Logistic Regression, Decision Tree, Random Forest, XGBoost) using stratified holdout validation across Accuracy, Precision, Recall, F1-Score, and ROC-AUC.
5. **Algorithmic Explainability:** Implement TreeSHAP for global feature ranking and directionality analysis, and LIME for local case-study interpretability.
6. **Executive Business Intelligence Delivery:** Synthesize findings into actionable operational recommendations and design an enterprise-grade, four-page Power BI dashboard.

### 4.3 Core Research Questions
- **RQ1 (Demographic Profiling):** Which demographic and financial attributes most strongly differentiate subscribing customers from non-subscribers?
- **RQ2 (Campaign Optimization):** At what operational threshold does contact frequency suffer severe diminishing returns, and how does seasonality impact conversion efficiency?
- **RQ3 (Predictive Discrimination):** Can gradient boosted decision trees outperform classical linear and single-tree architectures in pre-contact lead ranking without relying on post-contact duration data?
- **RQ4 (Model Explainability):** How do global SHAP feature attributions and local LIME explanations translate into actionable conversational guidance for frontline banking agents?

### 4.4 Project Scope & Boundaries
- **In Scope:** Retail bank marketing analysis, term deposit subscription propensity prediction, pre-contact feature engineering, supervised classification modeling, model explainability (SHAP/LIME), operational policy synthesis, and Power BI visualization.
- **Out of Scope (Explicit Clarifications):** This platform is **NOT** a credit-default prediction system, credit underwriting engine, anti-money laundering (AML) monitor, fraud detection pipeline, or customer churn forecasting model. Predictions apply specifically to outbound marketing conversion for fixed-term deposits. Financial ROI figures presented reflect scenario simulations, as exact institutional call-center labor contracts and deposit margins were not published in the source dataset.

---

## 5. Dataset Provenance, Taxonomy & Ethical Context

### 5.1 Dataset Provenance
The analysis is conducted upon the widely validated Portuguese Retail Bank Marketing Dataset, initially collected by Moro, Cortez, and Rita (2014) from direct telemarketing campaigns executed by a major Portuguese retail bank between May 2008 and November 2010. The cohort under study comprises **11,162 customer records** across **16 predictive attributes** and one binary target variable (`deposit`).

### 5.2 Attribute Taxonomy
The feature space is structured across four foundational operational domains:

| Domain | Attribute | Data Type | Description & Measurement Scale |
|---|---|---|---|
| **Customer Demographics** | `age` | Integer | Customer age in years (Range: 18 to 95) |
| | `job` | Categorical | Type of occupation (12 categories including admin, blue-collar, retired, student, etc.) |
| | `marital` | Categorical | Marital status (`divorced`, `married`, `single`) |
| | `education` | Categorical | Educational attainment (`primary`, `secondary`, `tertiary`, `unknown`) |
| **Financial Baseline** | `default` | Binary | Has credit currently in default? (`yes`, `no`) |
| | `balance` | Numeric | Average yearly account balance in Euros (€) (Range: -€6,847 to €81,204) |
| | `housing` | Binary | Has an active housing mortgage loan? (`yes`, `no`) |
| | `loan` | Binary | Has an active personal unsecured loan? (`yes`, `no`) |
| **Current Campaign** | `contact` | Categorical | Telecommunication contact type (`cellular`, `telephone`, `unknown`) |
| | `day` | Integer | Last contact day of the calendar month (1 to 31) |
| | `month` | Categorical | Last contact month of the calendar year (`jan` to `dec`) |
| | `campaign` | Integer | Number of contacts performed during *this* campaign for this customer |
| | `duration` | Integer | Last call length in seconds (**Quarantined to EDA — Leakage**) |
| **Previous Touchpoints** | `pdays` | Integer | Days passed after customer was last contacted from prior campaign (-1 = never contacted) |
| | `previous` | Integer | Number of contacts performed before this campaign for this customer |
| | `poutcome` | Categorical | Outcome of the previous marketing campaign (`failure`, `other`, `success`, `unknown`) |
| **Target Variable** | `deposit` | Binary | Has the client subscribed to a term deposit? (`yes`: 1, `no`: 0) |

---

## 6. Data Quality Assessment & Hygiene Audit

### 6.1 Missing Value and Null Inspection
A programmatic inspection of the raw dataset confirmed zero true `NaN` or unallocated null entries across all 11,162 rows and 17 columns. The dataset possesses complete structural completeness.

### 6.2 Programmatic Audit of "Unknown" Values
In direct marketing data, string entries coded as `"unknown"` represent missing or unrecorded information. A rigorous analysis was conducted to distinguish benign missingness from informative behavioral signals:

| Column | "Unknown" Count | Percentage | Analytical Interpretation & Handling Strategy |
|---|---:|---:|---|
| `poutcome` | 8,326 | 74.59% | **Informative Behavioral Signal:** Cross-tabulation with `pdays` reveals that 8,324 of these 8,326 records possess `pdays = -1` (never previously contacted). "Unknown" does not reflect data loss; it denotes a **first-time campaign prospect**. Preserved as an independent category. |
| `contact` | 2,346 | 21.02% | **Channel Missingness:** Unrecorded communication channel. Preserved as a distinct category because channel absence strongly correlates with lower engagement. |
| `education` | 497 | 4.45% | **Demographic Non-response:** Modest proportion (4.45%). Kept as a separate categorical level to avoid imputation bias. |
| `job` | 70 | 0.63% | **Negligible Missingness:** Represents only 0.63% of the cohort. Maintained as an independent category. |

### 6.3 Duplicate Record Audit
A row-level hash deduplication check confirmed **zero identical duplicate records** across the entire 11,162 customer cohort.

### 6.4 Outlier Analysis
Continuous numerical features were examined for extreme distributional skewness:
- **`balance`:** Displays extreme right-skewness, spanning from -€6,847 to €81,204, with a median of €550 and mean of €1,528. Negative balances indicate overdrawn accounts. Outliers represent genuine high-net-worth retail banking customers and were preserved to allow tree-based algorithms to discover high-liquidity threshold rules.
- **`campaign`:** Exhibits a 99th percentile of 13 contacts, yet reaches a maximum of 63 contacts.
- **`previous`:** Displays a 99th percentile of 10 prior contacts, with an extreme maximum of 58 contacts.

![Figure 1: Outlier Distributions for Campaign and Previous Contacts](figures/notebook_graphs/02_outliers_campaign_previous.png)
*Figure 1: Boxplot and distribution diagnostics for campaign frequency and historical contacts, illustrating long-tail outliers.*

---

## 7. Target Distribution & Data Leakage Prevention

### 7.1 Target Class Balance & SMOTE Evaluation
In classification tasks, extreme class imbalance (e.g., 95% non-subscribers vs 5% subscribers) requires synthetic over-sampling techniques like SMOTE or cost-sensitive loss weighting. An empirical audit of the target variable `deposit` revealed:
- **Subscribed (`yes`):** 5,289 customers (**47.38%**)
- **Did Not Subscribe (`no`):** 5,873 customers (**52.62%**)
- **Imbalance Ratio:** 1.11 : 1

![Figure 2: Target Class Balance Distribution](figures/notebook_graphs/01_class_distribution.png)
*Figure 2: Empirical distribution of the target variable `deposit`, confirming a balanced cohort of 47.4% subscribers vs 52.6% non-subscribers.*

> **Key Architectural Decision — SMOTE Rejection:**  
> The target variable differs by merely 5.24 percentage points. The class ratio of 1.11:1 represents a balanced distribution. Applying SMOTE to a balanced dataset would introduce synthetic noise, dilute authentic feature covariance, and artificially distort decision boundaries. SMOTE was formally rejected as technically unjustified.

### 7.2 Data Leakage Quarantine: The `duration` Attribute
A critical analytical risk in telemarketing modeling is **post-contact target leakage** driven by call length (`duration`).
- In the raw data, subscribers experienced an average call duration of 537.3 seconds (~9.0 minutes), whereas non-subscribers averaged 221.2 seconds (~3.7 minutes).
- The bivariate correlation between `duration` and `deposit` is $r = 0.45$, the highest in the dataset.
- **The Leakage Flaw:** Call duration is strictly unknown *before* the call is placed. A predictive model that includes `duration` achieves an unrealistically high synthetic accuracy (>90%) during training. However, when deployed in production to score leads *prior* to dialing, `duration` is missing, causing model performance to collapse.
- **Enforced Governance:** `duration` was completely removed from all feature spaces in Notebook 02 prior to predictive modeling in Notebook 05. It was retained solely in Notebook 04 for descriptive post-call conversational analysis.

---

## 8. Data Preprocessing & Feature Engineering

### 8.1 Engineered Predictive Features
To maximize the predictive signal available before placing a call, domain-specific feature engineering was executed:
1. **`was_previously_contacted` (Binary Indicator):**
   $$	ext{was\_previously\_contacted} = egin{cases} 1 & 	ext{if } 	ext{previous} > 0 \ 0 & 	ext{if } 	ext{previous} = 0 \end{cases}$$
   *Empirical Justification:* Customers with prior campaign contact demonstrate a 67.1% subscription rate compared to 40.7% for first-time contacts.
2. **`age_group` (Demographic Life-Stage Binning):**
   Continuous age was segmented into four demographic cohorts:
   - `Young (18-35)`: 4,371 customers (50.1% subscription rate)
   - `Middle-aged (36-55)`: 5,307 customers (41.3% subscription rate)
   - `Senior (56-70)`: 1,211 customers (56.8% subscription rate)
   - `Elder (71+)`: 273 customers (79.9% subscription rate)
3. **`month` (Chronological Encoding):** Mapped calendar abbreviations (`jan` through `dec`) to continuous cyclical and ordinal integers (1 through 12).

### 8.2 Categorical One-Hot Encoding
Nominal attributes without intrinsic ordering (`job`, `marital`, `contact`, `poutcome`) were transformed via `pd.get_dummies(drop_first=False)`. This expanded the feature space to **34 clean predictive attributes**, ensuring gradient boosted and linear models interpret categorical boundaries without assuming false ordinal hierarchy.

### 8.3 Feature Scaling & Leakage Isolation
To support linear models (Logistic Regression), continuous numerical features (`age`, `balance`, `day`, `campaign`, `pdays`, `previous`) were scaled using `StandardScaler`. The scaler was fitted strictly upon the training partition ($X_{	ext{train}}$) and subsequently transformed both $X_{	ext{train}}$ and $X_{	ext{test}}$, completely eliminating distributional leakage from the test partition.

---

## 9. Exploratory Data Analysis: Customer Demographic Profiling

Exploratory data analysis revealed profound structural differences between subscribing and non-subscribing retail banking clients across multiple demographic and balance-sheet dimensions.

### 9.1 Occupational Dynamics
Occupation is a primary determinant of liquidity and financial goals:
- **Students (74.7% conversion)** and **Retired individuals (66.3% conversion)** demonstrate the highest propensity to subscribe to term deposits. Students frequently seek low-risk deposit yields for education savings, while retirees prioritize capital preservation and guaranteed fixed income.
- **Blue-collar workers (36.4%)** and **Services personnel (39.9%)** exhibit the lowest conversion yields, reflecting tighter discretionary cash flows and lower available liquidity.
- **Management (50.7%)** represents the largest single volume segment (2,566 clients) and converts slightly above baseline average.

![Figure 3: Subscription Rate by Job Type](figures/notebook_graphs/03_job_vs_deposit.png)
*Figure 3: Term deposit subscription rate and customer volume distributed across 12 occupational categories.*

### 9.2 The Non-Linear U-Shaped Age Curve
Age does not exhibit a linear relationship with term deposit uptake:
- Younger customers under 35 convert at 50.1%, driven by early career savings accumulation.
- Middle-aged customers (36–55) drop to 41.3% conversion, as family expenses, mortgage commitments, and child education absorb liquidity.
- Subscription propensity rebounds sharply among Seniors (56–70 at 56.8%) and peaks dramatically among Elderly clients (71+ at 79.9%).

![Figure 4: Age Distribution and Subscription Dynamics](figures/notebook_graphs/03_age_vs_deposit.png)
*Figure 4: Bivariate distribution of age versus term deposit subscription, illustrating the pronounced U-shaped conversion curve.*

### 9.3 Financial Liquidity & Account Balances
Subscribing customers maintain substantially stronger liquidity profiles:
- Mean account balance for subscribers is **€1,804.20**, compared to **€1,280.23** for non-subscribers (+40.9% higher).
- Boxplot analysis confirms that while median balances are modest, the upper quartiles and outlier distributions for subscribers reach significantly higher liquidity tiers.

![Figure 5: Account Balance and Age Boxplot Distributions](figures/notebook_graphs/03_balance_age_boxplot.png)
*Figure 5: Boxplot distributions of yearly account balance segmented by age group and subscription outcome.*

### 9.4 Debt Burden: The Impact of Active Loans
Existing debt commitments act as severe dampeners on term deposit uptake:
- **Housing Loan:** Clients with an active mortgage convert at only **36.6%**, whereas debt-free housing clients convert at **57.0%** (a 20.4 percentage point difference).
- **Personal Loan:** Clients with active personal loans convert at **33.2%**, compared to **49.5%** for clients without personal debt.
- **Dual Debt Burden:** Clients burdened with both housing and personal loans convert at a meager **29.8%**.

![Figure 6: Subscription Rate by Housing and Personal Loan Status](figures/notebook_graphs/03_loans_vs_deposit.png)
*Figure 6: Impact of housing and personal loan obligations on term deposit subscription probability.*

---

## 10. Exploratory Data Analysis: Campaign Operations & Seasonality

### 10.1 Contact Frequency & The Law of Diminishing Returns
A critical question in call-center operations is: *How many times should a customer be contacted before outreach becomes counter-productive?*
- A single contact achieves a **53.4%** subscription rate.
- Contacts 2 through 4 maintain acceptable conversion rates between **46.8%** and **51.2%**.
- At 5 contacts, conversion collapses to **31.5%**.
- Beyond 10 contacts, conversion decays below **18%**, generating customer irritation and wasted agent labor.

![Figure 7: Subscription Rate vs Number of Campaign Contacts](figures/notebook_graphs/04_campaign_contacts.png)
*Figure 7: Impact of campaign contact frequency on conversion rate and call volume, highlighting the 4-contact threshold.*

> **Operational Insight:**  
> Repeatedly dialing a prospect more than 4 times yields rapidly diminishing returns. The bank should establish a mandatory operational cap limiting outreach to 3–4 calls per customer per campaign.

### 10.2 The May Paradox: Seasonal Misallocation
A striking operational inefficiency was uncovered in monthly calling volumes:
- **May** accounts for **2,824 contacts** (25.3% of the entire annual marketing effort), yet delivers a dismal **32.8% subscription rate** (the lowest conversion month of the year).
- In contrast, **March (89.9%)**, **September (84.3%)**, **October (82.1%)**, and **December (90.9%)** achieve outstanding conversion yields, yet receive less than 15% of total calling volume combined.

![Figure 8: Monthly Campaign Volume vs Subscription Rate](figures/notebook_graphs/04_month_vs_deposit.png)
*Figure 8: Monthly campaign volume versus empirical subscription rate, illustrating the severe operational inefficiency of May.*

### 10.3 Prior Campaign Outcome (`poutcome`)
Historical campaign performance is the single most decisive pre-contact signal available:
- **Previous Success (`poutcome = success`):** Delivers an astonishing **91.3% conversion rate**. Past customer behavior is the strongest predictor of future product uptake.
- **Previous Failure (`poutcome = failure`):** Delivers **50.3% conversion**—still higher than first-time outreach, proving that prior brand familiarity increases conversion even after an initial rejection.
- **First-Time Outreach (`poutcome = unknown`):** Averages **40.7% conversion**.

![Figure 9: Previous Campaign Outcome vs Current Subscription](figures/notebook_graphs/04_poutcome_vs_deposit.png)
*Figure 9: Conversion rate segmented by previous campaign outcome (`poutcome`).*

### 10.4 Correlation Heatmap
A correlation matrix across continuous features highlights key associations:

![Figure 10: Correlation Heatmap Across Features](figures/notebook_graphs/04_correlation_heatmap.png)
*Figure 10: Correlation matrix across numerical attributes, highlighting the strong correlation of `duration` (leakage) and the relationships among `pdays`, `previous`, and `campaign`.*

---

## 11. Methodology & End-to-End System Architecture

The technical architecture is structured across five sequential operational layers:

```
[Raw Bank Dataset: 11,162 Records]
                │
                ▼
┌─────────────────────────────────────────┐
│ Layer 1: Data Hygiene & Audit           │
│ - Zero true nulls verified              │
│ - "unknown" behavioral decoding         │
│ - Deduplication & outlier audit         │
└─────────────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────┐
│ Layer 2: Leakage & Preprocessing        │
│ - Strict quarantine of `duration`       │
│ - Rejection of SMOTE (balanced cohort)  │
│ - One-hot encoding & StandardScaler     │
│ - Stratified 80/20 train/test split     │
└─────────────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────┐
│ Layer 3: Model Benchmark (34 Features)  │
│ - Logistic Regression (Baseline Linear) │
│ - Decision Tree (Interpretable Tree)    │
│ - Random Forest (Ensemble Bagging)      │
│ - XGBoost (Champion Gradient Boosting)  │
└─────────────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────┐
│ Layer 4: Model Explainability           │
│ - Global: TreeSHAP (2,233 test records) │
│ - Local: LIME (Case A & Case B)         │
└─────────────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────┐
│ Layer 5: Business Intelligence Delivery │
│ - 3-Tier Customer Priority Matrix       │
│ - Operational Policy Caps (<= 4 calls)  │
│ - Four-Page Power BI Executive Dashboard│
└─────────────────────────────────────────┘
```

### 11.1 Stratified Train-Test Partitioning
The dataset was split using an 80/20 stratified holdout scheme with a fixed random seed (`random_state=42`):
- **Training Set:** 8,929 customer records (52.6% non-subscribers, 47.4% subscribers)
- **Test Set:** 2,233 customer records (52.6% non-subscribers, 47.4% subscribers)
- **Engineered Feature Space:** 34 predictive features (excluding `duration` and target `deposit`).

---

## 12. Predictive Model Development & Comparative Benchmarking

Four classification models representing diverse algorithmic families were trained and evaluated on the identical 2,233 test cohort.

### 12.1 Algorithms Evaluated
1. **Logistic Regression:** Serves as the transparent linear baseline. Regularized with L2 ridge penalty ($C=1.0$, `max_iter=1000`). Coefficients provide direct log-odds interpretation.
2. **Decision Tree Classifier:** Single interpretable decision tree (`max_depth=5`, `min_samples_leaf=20`). Provides intuitive visual decision rules.
3. **Random Forest Classifier:** Bagged ensemble of 100 de-correlated decision trees (`n_estimators=100`, `max_depth=10`, `min_samples_leaf=10`). Reduces variance and provides stable Gini feature importances.
4. **Extreme Gradient Boosting (XGBoost):** Optimized gradient boosted decision tree ensemble (`n_estimators=200`, `max_depth=5`, `learning_rate=0.1`, `subsample=0.8`, `colsample_bytree=0.8`, `eval_metric='logloss'`).

### 12.2 Comparative Benchmark Results
The verified empirical performance across all four models is summarized below:

| Classifier Model | Architecture Family | Accuracy | Precision | Recall | F1-Score | ROC-AUC | Champion Status |
|---|---|---:|---:|---:|---:|---:|---|
| **Logistic Regression** | Linear (L2 Regularized) | 0.6776 | 0.6886 | 0.5832 | 0.6315 | 0.7313 | Baseline |
| **Decision Tree** | Single Tree (`max_depth=5`) | 0.6686 | **0.8206** | 0.3847 | 0.5238 | 0.7323 | Interpretable |
| **Random Forest** | Ensemble (Bagging, 100 trees) | 0.7147 | 0.7539 | 0.5907 | 0.6624 | 0.7770 | Robust Ensemble |
| **XGBoost** | Ensemble (Gradient Boosting) | **0.7385** | 0.7718 | **0.6361** | **0.6974** | **0.7898** | **CHAMPION MODEL** |

![Figure 11: Multi-Metric Model Comparison](figures/model_evaluation/05_model_comparison.png)
*Figure 11: Comparative benchmark performance across Accuracy, Precision, Recall, F1-Score, and ROC-AUC.*

### 12.3 Champion Selection Rationale: Why XGBoost Wins
- **F1-Score Champion (0.6974):** While Decision Tree achieves higher Precision (0.8206), its Recall collapses to 0.3847, missing over 61% of genuine subscribers. XGBoost provides the optimal harmonic balance between Precision (0.7718) and Recall (0.6361).
- **ROC-AUC Champion (0.7898):** XGBoost achieves the highest Receiver Operating Characteristic Area Under the Curve (0.7898 vs 0.7770 for Random Forest and 0.7313 for Logistic Regression). In banking lead prioritization, ROC-AUC measures the model's ability to rank high-propensity leads above low-propensity prospects across all probability thresholds.

![Figure 12: Receiver Operating Characteristic (ROC) Curves](figures/model_evaluation/05_roc_curves.png)
*Figure 12: Receiver Operating Characteristic (ROC) curves benchmarked across all four classification models.*

### 12.4 Auxiliary Model Inspection: Coefficients & Feature Importances
To validate internal model mechanics, linear coefficients and tree-based importances were inspected:
- **Logistic Regression Coefficients:** Confirm that `poutcome_success`, `month` (spring/autumn), and `contact_cellular` carry the largest positive log-odds weights, while `contact_unknown` and `housing` carry strong negative weights.
- **Decision Tree & Random Forest Importances:** Tree splits consistently isolate `poutcome_success`, `contact_unknown`, `month`, and `balance` as primary split criteria.

![Figure 13: Logistic Regression Coefficients](figures/model_evaluation/05_lr_coefficients.png)
*Figure 13: Feature coefficients from the Logistic Regression baseline.*

![Figure 14: Decision Tree Feature Importance](figures/model_evaluation/05_dt_feature_importance.png)
*Figure 14: Gini feature importance ranking from the Decision Tree model.*

![Figure 15: Random Forest Feature Importance](figures/model_evaluation/05_rf_feature_importance.png)
*Figure 15: Mean decrease in impurity feature importance ranking from the Random Forest model.*

---

## 13. Detailed Evaluation Metrics & Confusion Matrix Analysis

### 13.1 Confusion Matrix Breakdown
Evaluating the 2,233 test records (1,175 actual non-subscribers, 1,058 actual subscribers):

| Model | True Negatives (TN) | False Positives (FP) | False Negatives (FN) | True Positives (TP) | Total |
|---|---:|---:|---:|---:|---:|
| **Logistic Regression** | 871 | 304 | 441 | 617 | 2,233 |
| **Decision Tree** | 1,086 | 89 | 651 | 407 | 2,233 |
| **Random Forest** | 971 | 204 | 433 | 625 | 2,233 |
| **XGBoost (Champion)** | **976** | **199** | **385** | **673** | **2,233** |

![Figure 16: Confusion Matrices Across Benchmark Models](figures/model_evaluation/05_confusion_matrices.png)
*Figure 16: Confusion matrix heatmaps for all four evaluated classifiers on the 2,233 holdout test set.*

### 13.2 Banking Cost Trade-off: Precision vs Recall
In outbound telemarketing, classification errors carry distinct commercial costs:
- **False Positive (FP):** Model predicts "Yes" but client says "No". Cost = ~5 to 8 minutes of wasted call-center labor.
- **False Negative (FN):** Model predicts "No" but client would have subscribed. Cost = Forfeited term deposit liquidity and missed interest margin.
- **XGBoost's Superior Balance:** XGBoost limits False Positives to 199 (only 17.0% false outreach rate on negative clients) while capturing 673 True Positives (capturing nearly 2 out of 3 total subscribers in the population without any post-contact duration data).

---

## 14. Global Model Interpretability: Empirical SHAP Attribution

To comply with banking model governance frameworks, the champion XGBoost model was interpreted using **TreeSHAP** (Lundberg & Lee, 2017) across the entire 2,233 test cohort.

### 14.1 Top 10 Global Features by Mean Absolute SHAP Value
SHAP values measure the average marginal contribution of each feature to the model's log-odds output:

| Rank | Feature Name | Mean \|SHAP\| Value | Directional Business Interpretation |
|---:|---|---:|---|
| **1** | `month` | **0.3409** | Timing/seasonality is the single most influential predictor. |
| **2** | `poutcome_success` | **0.2698** | Previous campaign success dramatically shifts predictions toward "Yes". |
| **3** | `contact_unknown` | **0.2364** | Unrecorded contact channel strongly pushes predictions toward "No". |
| **4** | `day` | **0.2152** | Contact timing within the month (late vs early cycle liquidity). |
| **5** | `balance` | **0.2080** | Higher account liquidity provides investable surplus for deposits. |
| **6** | `age` | **0.1740** | Non-linear age dynamics (youth and retirement life-stages). |
| **7** | `housing` | **0.1729** | Active mortgage debt suppresses investment capacity. |
| **8** | `contact_cellular` | **0.1358** | Verified mobile channel promotes direct accessibility and engagement. |
| **9** | `pdays` | **0.1180** | Recency of prior campaign interactions. |
| **10** | `campaign` | **0.1106** | Excessive contact frequency negatively impacts subscription probability. |

![Figure 17: Top 10 SHAP Feature Importances (XGBoost)](figures/model_evaluation/05_shap_bar.png)
*Figure 17: Mean absolute SHAP values for the top 10 features influencing the champion XGBoost model.*

### 14.2 Feature Directionality via SHAP Beeswarm Plot
The SHAP summary beeswarm plot reveals how high vs low feature values influence predictions:
- **`poutcome_success` (Red dots on right):** High value ($=1$) strongly drives positive SHAP values (+1.5 to +2.5 log-odds), making subscription overwhelmingly likely.
- **`housing` (Red dots on left):** Having a housing loan ($=1$) consistently pushes SHAP values to the negative side (-0.4 to -0.8), reducing conversion probability.
- **`balance` (Red dots on right):** High balances consistently shift predictions toward subscription.
- **`contact_unknown` (Red dots on left):** Lack of verified contact information strongly suppresses subscription likelihood.

![Figure 18: SHAP Summary Beeswarm Plot](figures/model_evaluation/05_shap_beeswarm.png)
*Figure 18: SHAP summary beeswarm plot illustrating feature value distributions and their positive/negative impact on subscription log-odds.*

---

## 15. Local Model Explainability: LIME Case Studies

To support frontline relationship managers during outbound sales calls, **Local Interpretable Model-agnostic Explanations (LIME)** (Ribeiro et al., 2016) was implemented. LIME builds local surrogate models explaining why a specific individual customer received their predicted probability.

### 15.1 Case Study A: High-Propensity Subscriber (True Positive)
- **Profile:** Actual Label = Yes | Predicted Label = Yes | **Predicted Probability = 0.542**
- **Top Positive Drivers:**
  - `loan <= 0.00` (No personal loan): $+0.0802$ toward subscription.
  - `contact_cellular = 1.00` (Direct mobile contact): $+0.0777$ toward subscription.
  - `housing <= 0.00` (Debt-free housing): $+0.0763$ toward subscription.
  - `campaign <= 1.00` (First outreach attempt): $+0.0435$ toward subscription.
- **Frontline Action:** Client is debt-free and reachable. Relationship manager should offer standard term deposit with emphasis on capital growth.

![Figure 19: LIME Case Study A (Predicted Subscriber)](figures/model_evaluation/05_lime_example_yes.png)
*Figure 19: LIME local feature contributions for Case Study A (True Positive customer).*

### 15.2 Case Study B: Low-Propensity Non-Subscriber (True Negative)
- **Profile:** Actual Label = No | Predicted Label = No | **Predicted Probability = 0.194**
- **Top Negative Drivers:**
  - `housing = 1.00` (Active housing loan): Strongly suppresses subscription propensity.
  - `month = 5.00` (Contacted in May): Unfavorable seasonal window.
  - `poutcome_success = 0.00` (No prior success history): Low baseline trust.
- **Frontline Action:** Suppress from standard term deposit telemarketing call lists. If contacted, position debt consolidation or mortgage rate optimization rather than fixed-term deposits.

![Figure 20: LIME Case Study B (Predicted Non-Subscriber)](figures/model_evaluation/05_lime_example_no.png)
*Figure 20: LIME local feature contributions for Case Study B (True Negative customer).*

---

## 16. Strategic Business Translation & Operational Recommendations

To bridge predictive analytics into commercial practice, empirical findings were synthesized into an actionable customer targeting matrix and four operational rules:

### 16.1 Three-Tier Customer Prioritization Matrix

| Priority Tier | Target Criteria | Empirical Subscription Rate | Operational Marketing Action |
|---|---|---:|---|
| **Tier 1: Prime Leads** | `poutcome = success` OR (`job = retired` & `balance > €2,000`) | **> 75.0%** | **Immediate Priority Outreach:** Assign to senior relationship managers; pitch premium fixed-rate products. |
| **Tier 2: Qualified Leads** | `age <= 35`, `housing = no`, `loan = no` OR `job = student` | **55.0% – 74.7%** | **Digital & Mobile Engagement:** Engage via mobile app banners and tailored savings deposit offerings. |
| **Tier 3: Suppressed Leads** | `housing = yes`, `loan = yes`, `age 36-55`, `campaign > 4` | **< 30.0%** | **Deprioritize / Suppress:** Exclude from outbound telemarketing; redirect to automated email or debt management. |

![Figure 21: Subscription Rates Across Key Customer Segments](figures/notebook_graphs/06_segment_rates.png)
*Figure 21: Empirical subscription rates across strategic customer segments compared to the population baseline (47.4%).*

### 16.2 Core Operational Rules for Campaign Execution
1. **Rule 1 — Enforce Mandatory 4-Call Cap:** Immediately terminate outbound dialing after 4 unsuccessful contacts within a campaign cycle. Prevents contact fatigue and recovers ~25% of wasted call-center labor.
2. **Rule 2 — Retarget Historical Converters First:** Customers with `poutcome = success` convert at 91.3%. They should form the initial call wave in any new campaign launch.
3. **Rule 3 — Realign Seasonal Campaign Budgets:** Radically reduce outbound calling intensity in May (currently 25.3% of volume at 32.8% yield). Shift budget and agent staffing toward March, September, October, and December.
4. **Rule 4 — Implement Pre-Contact Model Scoring:** Deploy the champion XGBoost scoring pipeline to rank all eligible checking account holders. Outreach should proceed strictly down the probability deciles, terminating when marginal conversion drops below operational breakeven.

---

## 17. Interactive Power BI Executive Dashboard

To provide bank leadership and marketing executives with intuitive, interactive visibility, an enterprise-grade four-page Power BI dashboard (`CustomerIntelligence.pbix`) was implemented.

### 17.1 Page 1: Customer Overview
- **Core Business Question:** *What is the baseline demographic and balance-sheet composition of our customer cohort?*
- **Visual Structure:**
  - KPI summary cards displaying Total Cohort Size (11,162), Total Subscribers (5,289), Overall Conversion Rate (47.4%), and Mean Account Balance (€1,528).
  - Donut chart depicting balanced class distribution (~47.4% Yes vs 52.6% No).
  - Categorical column chart illustrating customer distribution across 12 occupational groups.
  - Age-group column chart showing Middle-aged (5,307) and Young (4,371) dominating cohort volume.
  - Stacked debt profile visual comparing housing and personal loan obligations.

![Figure 22: Power BI Dashboard — Customer Overview Page](figures/power_bi_dashboard/customer_overview.png)
*Figure 22: Power BI Dashboard Page 1 (Customer Overview), displaying cohort KPIs, demographic volume breakdowns, and debt distributions.*

### 17.2 Page 2: Customer Subscription Analysis
- **Core Business Question:** *Which specific demographic and financial segments convert at rates significantly above average?*
- **Visual Structure:**
  - Conversion breakdown across occupational groups, highlighting students (74.7%) and retirees (66.3%).
  - Life-stage subscription analysis showing the U-shaped age dynamic (Elder 71+ at 79.9%, Young at 50.1%, Middle-aged at 41.3%).
  - Liquidity analysis comparing conversion across balance tiers.
  - Loan encumbrance matrix confirming the severe conversion suppression among active debt holders.

![Figure 23: Power BI Dashboard — Customer Subscription Analysis Page](figures/power_bi_dashboard/subscription_analysis.png)
*Figure 23: Power BI Dashboard Page 2 (Customer Subscription Analysis), detailing empirical conversion yields across demographics and liquidity tiers.*

### 17.3 Page 3: Campaign Analysis
- **Core Business Question:** *How do outreach channels, contact frequencies, and seasonal timing affect marketing efficiency?*
- **Visual Structure:**
  - Dual-axis combo visual contrasting monthly call volume (bars) against empirical conversion rates (line), visually exposing the severe inefficiency of May.
  - Contact frequency diminishing returns curve with a reference marker at 4 contacts.
  - Historical campaign outcome comparison highlighting the 91.3% conversion rate of past converters.
  - Channel performance chart contrasting Cellular (54.3%) with Unknown (22.6%).

![Figure 24: Power BI Dashboard — Campaign Analysis Page](figures/power_bi_dashboard/campaign_analysis.png)
*Figure 24: Power BI Dashboard Page 3 (Campaign Analysis), illustrating the seasonal volume paradox and the 4-contact diminishing returns curve.*

### 17.4 Page 4: Model Results & Explainability
- **Core Business Question:** *How well do the machine learning models perform, which algorithm is best, and what drives its predictions?*
- **Visual Structure:**
  - Benchmark summary table presenting Accuracy, Precision, Recall, F1-Score, and ROC-AUC across all four evaluated algorithms.
  - Champion model KPI card designating XGBoost with F1-Score of 0.6974 and ROC-AUC of 0.7898.
  - Horizontal bar chart presenting the top 10 empirical SHAP feature impact scores.
  - Actionable segment targeting matrix providing operational criteria for frontline outreach.

![Figure 25: Power BI Dashboard — Model Results & Explainability Page](figures/power_bi_dashboard/model_results.png)
*Figure 25: Power BI Dashboard Page 4 (Model Results & Explainability), presenting model benchmark metrics, champion selection, and SHAP feature importance.*

---

## 18. Project Limitations, Ethical Considerations & Governance

### 18.1 Technical & Data Limitations
1. **Institutional Specificity:** The dataset originates from a Portuguese retail bank during 2008–2010. Macroeconomic factors (e.g., European Central Bank benchmark interest rates, consumer inflation) heavily influence deposit demand and may vary across contemporary jurisdictions.
2. **Absence of Unit Economics:** Granular financial metrics (exact hourly call-center agent wage, per-call telephony bandwidth cost, net interest margin per deposited Euro) were unrecorded, requiring simulated rather than audited financial ROI statements.
3. **Probabilistic Nature:** Lead scores represent statistical probabilities rather than definitive guarantees of customer subscription.

### 18.2 Ethical Considerations & Algorithmic Fairness
- **Demographic Non-Discrimination:** While the model identifies higher conversion among elderly and student cohorts, bank policies must ensure that younger or middle-aged customers are not unfairly denied access to high-yield financial savings instruments.
- **Consumer Privacy & Contact Respect:** The mandatory 4-call cap directly supports consumer protection and fair treatment principles, preventing predatory or harassing telemarketing behavior.

---

## 19. Project Conclusion & Key Takeaways

This project designed, benchmarked, and deployed a complete **Customer Intelligence & Risk Profiling Platform for Banking Analytics**. Key outcomes include:
1. **Elimination of Target Leakage:** By identifying and quarantining call duration (`duration`), the predictive model operates strictly on pre-contact attributes, ensuring production viability.
2. **Empirical Champion:** Extreme Gradient Boosting (XGBoost) demonstrated superior performance, achieving an F1-Score of 0.6974 and ROC-AUC of 0.7898 on an unseen test cohort.
3. **Actionable Explainability:** TreeSHAP identified month, prior success, contact channel, and account balance as primary macro drivers, while LIME provided individualized rationale for sales call personalization.
4. **Commercial Strategy:** A 4-contact maximum policy, seasonal reallocation away from May, and a four-page Power BI dashboard bridge technical machine learning into actionable banking operations.

---

## 20. Academic References

1. **Moro, S., Cortez, P., & Rita, P. (2014).** A data-driven approach to predict the success of bank telemarketing. *Decision Support Systems*, 62, 22–31. https://doi.org/10.1016/j.dss.2014.03.001
2. **Chen, T., & Guestrin, C. (2016).** XGBoost: A scalable tree boosting system. *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining*, 785–794. https://doi.org/10.1145/2939672.2939785
3. **Lundberg, S. M., & Lee, S.-I. (2017).** A unified approach to interpreting model predictions. *Advances in Neural Information Processing Systems (NeurIPS 2017)*, 30, 4765–4774.
4. **Ribeiro, M. T., Singh, S., & Guestrin, C. (2016).** "Why should I trust you?": Explaining the predictions of any classifier. *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining*, 1135–1144. https://doi.org/10.1145/2939672.2939778
5. **Breiman, L. (2001).** Random Forests. *Machine Learning*, 45(1), 5–32. https://doi.org/10.1023/A:1010933404324
6. **Chawla, N. V., Bowyer, K. W., Hall, L. O., & Kegelmeyer, W. P. (2002).** SMOTE: Synthetic minority over-sampling technique. *Journal of Artificial Intelligence Research*, 16, 321–357.
7. **Pedregosa, F., et al. (2011).** Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research*, 12, 2825–2830.

---

## 21. Appendix: Project Audit & Technical Runbook

### 21.1 Software & Environment Specifications
- **Operating System:** Microsoft Windows 11 Home (64-bit)
- **Programming Language:** Python 3.13.15 (MSC v.1944 64-bit)
- **Core Analytics Libraries:** Pandas 3.0.6, NumPy 2.5.3, Scikit-Learn 1.6.1, XGBoost 3.4.1, SHAP 0.52.0, LIME 0.2.0.1
- **Visualization:** Matplotlib 3.11.2, Seaborn 0.13.2, Power BI Desktop 2.159.883.0
- **Report Generation Engines:** Python-Docx 1.2.0, Headless Microsoft Edge (Chromium Engine)

### 21.2 Execution Verification Runbook
To reproduce the analytical findings:
1. Open the project root in terminal: `cd Customer_Intelligence_Risk_Profiling`
2. Launch Jupyter Lab: `jupyter lab`
3. Execute notebooks in sequence from `03_Notebooks/original_notebooks/`:
   - `01_data_overview.ipynb` (Audit & class balance verification)
   - `02_data_cleaning.ipynb` (Hygiene, encoding & feature engineering)
   - `03_eda_customer_analysis.ipynb` (Customer demographic analysis)
   - `04_eda_campaign_analysis.ipynb` (Campaign operational analysis)
   - `05_predictive_modeling.ipynb` (Model training, evaluation, SHAP & LIME)
   - `06_business_insights.ipynb` (Strategic recommendations synthesis)
4. Open Power BI Dashboard: `05_PowerBI_Dashboard/CustomerIntelligence.pbix`
