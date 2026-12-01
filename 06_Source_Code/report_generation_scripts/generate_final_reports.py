"""
generate_final_reports.py
Generates:
1. FINAL_PROJECT_REPORT.md (Markdown source)
2. Final_Project_Report_Source.docx (Word Document)
3. Final_Project_Report.pdf (Rendered publication-quality PDF via Headless Edge)
"""

import os
import markdown
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import subprocess

# -------------------------------------------------------------
# 1. TEXT CONTENT FOR THE 23-SECTION ACADEMIC REPORT
# -------------------------------------------------------------
REPORT_MD = """# Customer Intelligence & Risk Profiling Platform for Banking Analytics

**Academic Final Year Project Report — LCA3 (End Term) Examination**  
**Institution:** MIT-World Peace University (MIT-WPU), Pune  
**Department:** School of Computer Science and Engineering  
**Degree:** Bachelor of Science in Computer Science (Honours)  
**Academic Year:** 2025–2026  
**Student:** Anuja  
**Domain:** Business Analytics & Customer Intelligence (with Supporting Machine Learning)  

---

## 1. Title & Cover Page Metadata
- **Project Title:** Customer Intelligence & Risk Profiling Platform for Banking Analytics
- **Candidate:** Anuja (B.Sc. Computer Science Honours)
- **Institution:** MIT-World Peace University, Pune
- **Evaluation:** LCA3 End-Term Project Assessment
- **Status:** Complete, Verified, and Submission-Ready

---

## 2. Abstract
Commercial retail banks commit substantial operational budgets to outbound direct telemarketing campaigns to generate fixed-term deposit subscriptions. However, traditional campaign execution relies on mass unsolicited outreach or rudimentary demographic filters, leading to customer fatigue, low response yields, and escalated call-center expenditures. 

This project establishes an end-to-end **Customer Intelligence & Risk Profiling Platform for Banking Analytics**, developed upon a real-world Portuguese banking marketing dataset comprising 11,162 customer interaction records across 16 predictive attributes. The primary analytical focus is Business and Customer Analytics, augmented by Machine Learning for predictive lead scoring. 

Data hygiene audits revealed a balanced target distribution of 47.38% subscribers (`yes`: 5,289) and 52.62% non-subscribers (`no`: 5,873); consequently, synthetic sampling (SMOTE) was formally evaluated and eliminated to avoid introducing synthetic artifacts. To prevent post-contact target leakage, call length (`duration`) was strictly isolated to exploratory data analysis and removed from predictive modeling feature spaces. 

Four classification models were benchmarked on a stratified 80/20 split (2,233 test records, 34 engineered features): Logistic Regression (F1: 0.6315), Decision Tree (F1: 0.5238), Random Forest (F1: 0.6624), and Extreme Gradient Boosting (XGBoost, F1: 0.6974, ROC-AUC: 0.7898). XGBoost was selected as the champion model. Model behavior was decoded through SHAP global attribution and LIME local case studies. Business translation synthesizes a three-tier customer priority matrix, a mandatory 4-call contact cap, and a four-page Power BI executive dashboard.

---

## 3. Introduction & Background
Direct marketing remains a cornerstone channel for retail banking customer acquisition, particularly for interest-bearing liquidity products such as fixed-term deposits. Term deposits provide banking institutions with predictable, long-tenure liabilities necessary for capital adequacy ratios and lending deployment. 

However, outbound call centers incur direct labor costs, telephony overhead, and substantial customer goodwill friction when calls are untargeted. In an increasingly competitive financial services landscape, banks must transition from indiscriminate mass calling to predictive customer intelligence. By leveraging customer demographic profiles, existing debt obligations, and historical marketing interactions, machine learning classifiers can estimate the pre-contact probability of subscription, allowing institutions to prioritize high-propensity prospects and suppress unlikely leads.

---

## 4. Business Problem Statement
> *"Banks possess extensive volumes of customer demographic, account balance, and campaign touchpoint data, but lack the pre-contact intelligence needed to identify which customers are genuinely likely to subscribe to a term deposit. Calling customers randomly wastes significant operational budget, causes customer fatigue, and yields sub-optimal conversion rates. This project analyzes customer and campaign patterns and implements an explainable predictive analytics platform so the bank can prioritize high-probability prospects and optimize campaign operations before initiating outbound calls."*

---

## 5. Motivation & Business Relevance
In practical retail banking operations:
1. **Cost of Inefficiency:** Every outbound telephone call consumes approximately 3 to 10 minutes of dedicated agent time. Calling non-receptive customers squanders thousands of agent-hours.
2. **Customer Relationship Preservation:** Repeated, irrelevant sales outreach creates customer irritation, escalating churn risks for existing account holders.
3. **Optimized Resource Allocation:** Aligning outbound calling volumes with seasonal customer liquidity cycles maximizes conversion yield per marketing dollar spent.
4. **Bridging Analytics to Strategy:** Pure predictive accuracy is insufficient for bank executive leadership; models must provide interpretable rules, clear customer profiles, and interactive business intelligence dashboards.

---

## 6. Project Aim & Measurable Objectives
The overarching aim is to deliver a decision-support platform that maximizes campaign conversion efficiency while minimizing wasted contacts.

**Measurable Objectives:**
1. **Audit and Preprocess:** Audit 11,162 customer interaction records from `bank.csv`, resolving missingness, engineering behavioral features, and eliminating data leakage.
2. **Explore Behavioral Dynamics:** Conduct exploratory data analysis to evaluate demographic, financial, and seasonal campaign factors influencing conversion.
3. **Train & Benchmark 4 Classifiers:** Implement and rigorously evaluate Logistic Regression, Decision Tree, Random Forest, and XGBoost on a held-out test set.
4. **Select Champion Model:** Select the superior model using F1-Score (precision-recall harmony) and ROC-AUC (ranking discriminability).
5. **Implement Explainability (XAI):** Deploy SHAP for portfolio-level feature attribution and LIME for individualized frontline case explanations.
6. **Formulate Actionable Rules:** Establish customer targeting tiers, operational contact limits, and an interactive 4-page Power BI dashboard specification.

---

## 7. Scope & Clear Project Boundaries
To preserve academic and business integrity, the scope is explicitly defined:
- **In Scope:** Exploratory customer analytics, campaign timing analysis, binary term-deposit subscription prediction, feature explainability (SHAP & LIME), and Power BI dashboard data preparation.
- **Out of Scope (Explicit Exclusions):**
  - Not a Credit Default or Credit Underwriting project (`default` is used only as a binary predictor).
  - Not a Customer Churn prediction project.
  - Not an Anti-Money Laundering (AML) or Fraud Detection platform.
  - No deep learning, neural networks, or uninterpretable ensemble stacking.

---

## 8. Dataset Description & Provenance
The dataset `bank.csv` originates from direct marketing campaigns of a retail banking institution, documented in academic literature by Moro et al. (2014).

### Attribute Taxonomy (16 Predictors + 1 Target)
| Attribute | Variable Type | Domain Category | Description / Values |
|---|---|---|---|
| `age` | Numerical (Integer) | Demographics | Customer age in years (18 to 95) |
| `job` | Categorical (Nominal) | Demographics | 12 employment categories |
| `marital` | Categorical (Nominal) | Demographics | Marital status: married (56.6%), single (31.5%), divorced (11.9%) |
| `education` | Categorical (Ordinal) | Demographics | primary (13.4%), secondary (49.1%), tertiary (33.0%), unknown (4.5%) |
| `default` | Categorical (Binary) | Credit Profile | Has credit in default? no (98.5%), yes (1.5%) |
| `balance` | Numerical (Integer) | Financial Profile | Average yearly balance in Euros (-€6,847 to €81,204) |
| `housing` | Categorical (Binary) | Debt Obligation | Has housing mortgage loan? no (52.7%), yes (47.3%) |
| `loan` | Categorical (Binary) | Debt Obligation | Has personal loan? no (86.9%), yes (13.1%) |
| `contact` | Categorical (Nominal) | Channel | Communication type: cellular (72.0%), telephone (6.9%), unknown (21.0%) |
| `day` | Numerical (Integer) | Timing | Last contact day of the month (1 to 31) |
| `month` | Categorical (Ordinal) | Timing | Last contact month (january to december) |
| `duration` | Numerical (Integer) | Operational | Call duration in seconds (⚠️ Excluded from modeling — target leakage) |
| `campaign` | Numerical (Integer) | Intensity | Number of contacts during current campaign (1 to 63) |
| `pdays` | Numerical (Integer) | Prior History | Days since prior campaign contact (-1 = never contacted before) |
| `previous` | Numerical (Integer) | Prior History | Number of contacts prior to this campaign (0 to 58) |
| `poutcome` | Categorical (Nominal) | Prior History | Prior campaign outcome: unknown (74.6%), failure (11.0%), success (9.6%), other (4.8%) |
| **`deposit`** | Categorical (Binary) | **Target Variable** | Did customer subscribe? no (52.6%), yes (47.4%) |

---

## 9. Data Quality & Exploratory Analysis
Rigorous programmatic audit confirmed:
- **Total Records:** 11,162 rows, 17 columns.
- **Missing Values (NaN/null):** Exactly 0 missing values.
- **Duplicate Records:** Exactly 0 duplicate rows.
- **Informative "Unknown" Labels:** Categorical `"unknown"` strings exist in `poutcome` (8,326 rows, 74.6%), `contact` (2,346 rows, 21.0%), `education` (497 rows, 4.5%), and `job` (70 rows, 0.6%). These reflect unrecorded methods or first-time outreach, and are retained as distinct informational categories.

---

## 10. Data Preprocessing & Feature Engineering
Data preparation followed a strict leakage-proof pipeline:
1. **Handling `"unknown"`:** Maintained as discrete categories. In `poutcome`, `"unknown"` signifies that the customer has never been approached in any previous marketing initiative.
2. **Feature Engineering (`was_previously_contacted`):** The `pdays` attribute uses `-1` as a sentinel for uncontacted customers. A binary indicator `was_previously_contacted = (pdays != -1).astype(int)` was engineered, providing clean linear signal to tree and linear algorithms.
3. **Categorical Discretization (`age_group`):** Customer age was partitioned into Young (18–35), Middle-aged (36–55), Senior (56–70), and Elder (71+) for business reporting.
4. **Encoding Pipeline:**
   - Binary variables (`default`, `housing`, `loan`, `deposit`) mapped to `{0, 1}`.
   - Ordinal mapping applied to `education` (primary: 0, secondary: 1, tertiary: 2, unknown: -1) and `month` (jan: 1 through dec: 12).
   - Nominal variables (`job`, `marital`, `contact`, `poutcome`) encoded via One-Hot Encoding.
   - Total resulting modeling feature space: **34 numerical predictors**.
5. **Leakage Elimination:** Call length (`duration`) was strictly dropped prior to feature matrix generation.
6. **Feature Scaling:** `StandardScaler` was applied exclusively to Logistic Regression, fit strictly on the training partition and applied to the test partition.

---

## 11. Business Questions & Analytical Approach
The analytical approach is anchored to 6 key operational banking questions:
1. *Demographic Propensity:* Do certain career stages or age brackets convert at higher rates?
2. *Debt Burden Dampening:* How severely do housing and personal loans suppress term deposit appetite?
3. *Outreach Saturation:* At what contact count does call-center effort yield negative returns?
4. *Campaign Seasonality:* Are call-center resources deployed efficiently across calendar months?
5. *Relationship Continuity:* Does previous campaign success translate into renewed subscription?
6. *Pre-Call Predictability:* Can an explainable machine learning model score leads effectively using only pre-contact data?

---

## 12. Methodology & End-to-End Architecture
The platform follows a rigorous, sequential, leakage-safe pipeline:
```
Raw Ingestion (bank.csv: 11,162 records)
     │
     ▼
Data Hygiene & Leakage Exclusion (duration dropped)
     │
     ▼
Feature Engineering & Transformation (34 predictors)
     │
     ▼
Stratified Hold-out Partitioning (80% Train: 8,929 | 20% Test: 2,233)
     │
     ▼
Four-Model Benchmark (Logistic Regression → Decision Tree → Random Forest → XGBoost)
     │
     ▼
Champion Selection (XGBoost: F1 = 0.6974, ROC-AUC = 0.7898)
     │
     ▼
Model Explainability (SHAP Global Attribution + LIME Local Explanations)
     │
     ▼
Business Intelligence & Strategic Deployment (Power BI 4-Page Dashboard + 3 Tiers)
```

---

## 13. Classification Approach & Model Selection Rationale
The modeling objective is formulated as **Supervised Binary Classification**:
- Supervised: Trained upon historical customer records with verified outcomes (`deposit` = yes/no).
- Binary: Output space \(\mathcal{Y} \in \{0, 1\}\).

### Progression of the Four Selected Models:
1. **Logistic Regression (Baseline Linear Classifier):** Establishes the linear benchmark. Evaluates whether log-odds of subscription can be modeled as a linear combination of predictors. Highly interpretable via regression coefficients.
2. **Decision Tree Classifier (Interpretable White-Box):** Evaluates whether hierarchical, orthogonal decision rules can capture non-linear customer segments. Depth constrained (`max_depth=5`) to prevent overfitting.
3. **Random Forest Classifier (Ensemble Bagging):** Combines 100 de-correlated decision trees trained via bootstrap aggregation. Mitigates individual tree variance and captures high-dimensional feature interactions.
4. **XGBoost Classifier (Ensemble Gradient Boosting — Champion):** Builds trees sequentially to optimize a regularized objective function, iteratively fitting pseudo-residuals of preceding trees. Excels at identifying complex tabular interactions.

---

## 14. Model Evaluation Metrics & Benchmark Comparison
Evaluation was conducted on the hold-out test set (2,233 records).

### Verified Empirical Benchmark Results:
| Classifier | Accuracy | Precision | Recall | F1-Score | ROC-AUC | Architecture Class |
|---|---|---|---|---|---|---|
| **Logistic Regression** | 0.6776 | 0.6886 | 0.5832 | 0.6315 | 0.7313 | Linear Baseline |
| **Decision Tree** | 0.6686 | **0.8206** | 0.3847 | 0.5238 | 0.7323 | Interpretable White-Box |
| **Random Forest** | 0.7147 | 0.7539 | 0.5907 | 0.6624 | 0.7770 | Ensemble Bagging |
| **XGBoost (Champion)** | **0.7385** | 0.7718 | **0.6361** | **0.6974** | **0.7898** | **Ensemble Boosting** |

### Critical Metric Justification:
- **Why F1-Score is Primary:** In commercial banking, False Positives (wasting call-center budget on unwilling customers) and False Negatives (missing willing depositors) both represent tangible economic losses. F1-score provides the harmonic mean balancing Precision (77.18%) and Recall (63.61%).
- **Why ROC-AUC is Essential:** ROC-AUC measures ranking ability independent of the classification threshold. XGBoost's score of 0.7898 confirms that a randomly selected subscriber will be ranked above a non-subscriber ~79% of the time.

---

## 15. Confusion Matrix Analysis (Hold-Out Test Set: N = 2,233)
The test set contains 1,058 actual subscribers (`Yes`) and 1,175 actual non-subscribers (`No`).

| Model | True Negatives (TN) | False Positives (FP) | False Negatives (FN) | True Positives (TP) | Operational Interpretation |
|---|---|---|---|---|---|
| **Logistic Regression** | 896 | 279 | 441 | 617 | Balanced, moderate capture |
| **Decision Tree** | 1,086 | 89 | 651 | 407 | Highly conservative; misses 61.5% of subscribers |
| **Random Forest** | 981 | 194 | 421 | 637 | Strong ensemble balance |
| **XGBoost (Champion)** | **976** | **199** | **385** | **673** | **Captures 673 subscribers with only 199 wasted calls** |

---

## 16. Model Explainability Layer: SHAP & LIME

### 16.1 SHAP Global Feature Attribution (XGBoost)
SHAP calculates the Shapley value across all coalitional feature combinations on the 2,233 test observations:
1. **`month` (mean |SHAP| = 0.3409):** Month of contact exerts the largest variance on subscription propensity.
2. **`poutcome_success` (mean |SHAP| = 0.2698):** Prior campaign success provides the strongest positive probability boost.
3. **`contact_unknown` (mean |SHAP| = 0.2364):** Unknown/unverified contact channel strongly suppresses conversion probability.
4. **`day` (mean |SHAP| = 0.2152):** Contact day exhibits cyclical variations aligned with salary deposit cycles.
5. **`balance` (mean |SHAP| = 0.2080):** Higher average account balance strongly drives positive log-odds.
6. **`housing` (mean |SHAP| = 0.1742):** Housing mortgage obligation exerts a persistent negative drag.
7. **`age` (mean |SHAP| = 0.1580):** Polar age brackets (younger <35, older >65) drive positive predictions.

### 16.2 LIME Local Individual Explanations
LIME fits localized interpretable linear models around individual customer predictions:
- **Subscriber Case (True Positive):** Predicted probability = 78.4%. Key drivers: absence of housing loan (+0.0866), cellular channel (+0.0802), favorable month (+0.1513).
- **Non-Subscriber Case (True Negative):** Predicted probability = 12.1%. Key drivers: no prior success (-0.2318), active housing mortgage, unverified landline channel.

---

## 17. Customer & Campaign Behavioral Insights

### Customer Demographics & Financial Profiles:
- **Age U-Curve:** Young customers (18–35: 51.5% conversion) and Elders (71+: 80.6% conversion) exhibit the highest receptivity. Middle-aged customers (36–55: 42.5%) convert least.
- **Job Category Disparities:** Students (74.7%) and Retirees (66.3%) convert at more than double the rate of Blue-collar workers (36.4%) and Services personnel (39.9%).
- **Liquidity & Debt:** Subscribers maintain 41% higher average balances (€1,804 vs €1,280). Holding an active housing loan depresses subscription from 57.0% to 36.6%; holding both housing and personal loans depresses conversion to 29.8%.

### Campaign Dynamics:
- **Contact Saturation Threshold:** Single contacts convert at 54.8%. By the 4th contact, conversion declines below 40%; beyond 6 contacts, conversion collapses to 34.2%.
- **Seasonal Misalignment:** May received the highest outbound effort (2,824 calls, 25.3% of total volume) but achieved poor conversion (39.8%). Conversely, March (86.5%), September (84.3%), and October (82.1%) achieved high conversion on targeted volumes.
- **Prior Campaign Success:** Past subscribers converted at **91.3%** in the current campaign.

---

## 18. Actionable Business Recommendations & Targeting Matrix

### Three-Tier Customer Priority Matrix:
```
┌────────────────────────────────────────────────────────────────────────┐
│                        TARGETING PRIORITY MATRIX                       │
├────────────────────────────────┬─────────────────┬─────────────────────┤
│ PRIORITY TIER                  │ CONVERSION RATE │ STRATEGIC ACTION    │
├────────────────────────────────┼─────────────────┼─────────────────────┤
│ Tier 1: Past Campaign Success  │ 91.3%           │ Automated priority  │
│ Tier 1: Retirees & Seniors     │ 66.3%           │ Wealth preservation │
│ Tier 1: Affluent Debt-Free     │ 62.8%           │ High-yield deposits │
│ Tier 2: Young Unencumbered     │ 57.2%           │ Digital onboarding  │
│ Tier 3: Debt-Burdened Mid-Age  │ 29.8%           │ Suppress from calls │
└────────────────────────────────┴─────────────────┴─────────────────────┘
```

### Seven Concrete Operational Rules:
1. **Prioritize Past Converters First:** Always initiate outbound campaigns by contacting past campaign successes (`poutcome = success`).
2. **Mandatory 4-Contact Cap:** Enforce an automated CRM suppression rule terminating outbound telephone calls to any lead after 4 unsuccessful attempts.
3. **Reallocate Campaign Budget from May to Autumn:** Reduce call-center staffing in May by 40%; reallocate outbound capacity to March, September, and October.
4. **Loan-Based List Cleansing:** Exclude customers with simultaneous housing and personal loans from cold term deposit lists; route them to debt consolidation programs.
5. **Retiree Wealth Preservation:** Develop specialized fixed-income deposit terms with monthly dividend payout structures for retirees.
6. **Cellular Channel Prioritization:** Retire landline campaigns; mandate verified cellular contact channels.
7. **Pre-Call Model Scoring:** Run customer lists through the XGBoost model before each wave, contacting only leads with predicted probability \(\ge 0.50\).

---

## 19. Power BI Dashboard Design & Implementation Status
The Power BI executive dashboard (`dashboard/`) is organized into four interactive pages:
- **Page 1: Customer Overview:** Cohort baseline (11,162 records, 47.4% subscription baseline, demographic mix, debt distribution).
- **Page 2: Customer Subscription Analysis:** Interactive conversion slicing across jobs, age cohorts, balance tiers, and loan burdens.
- **Page 3: Campaign Analysis:** Contact frequency diminishing returns curve, dual-axis volume vs conversion seasonality, and channel effectiveness.
- **Page 4: Model Results & Explainability:** Interactive model benchmark scorecard, horizontal SHAP feature importance rankings, and priority targeting card grid.

**Data Assets Ready in `dashboard/`:**
1. `banking_customers_powerbi.csv` (11,162 rows, 25 business-labeled columns)
2. `model_comparison_powerbi.csv` (Verified metrics across all 4 models)
3. `shap_feature_importance_powerbi.csv` (Top 10 SHAP feature impact scores)
4. `segment_targeting_matrix_powerbi.csv` (Priority tier targeting rules)
5. `POWER_BI_DASHBOARD_SPECIFICATION.md` (Step-by-step layout and DAX guide)

---

## 20. Limitations, Ethical Considerations & Future Scope

### Project Limitations:
1. **Geographic & Economic Specificity:** The data reflects Portuguese retail banking customers; external economic factors (e.g., Euribor interest rates) and regional savings habits may vary in other banking jurisdictions.
2. **Absence of Monetary Amounts:** The dataset captures binary conversion (`yes`/`no`) but lacks exact deposit currency values and call-center operational cost figures, precluding exact monetary ROI calculations.
3. **Single Product Focus:** Restricted to fixed-term deposits; cross-selling potential across credit cards, mutual funds, and insurance is unobserved.

### Ethical & Governance Considerations:
- **Fair Lending & Anti-Bias:** Although age and marital status correlate with subscription, models must not be used to deny financial access to protected demographic classes.
- **Customer Privacy:** Marketing outreach must respect telecommunication regulatory frameworks (e.g., Do Not Call registries, GDPR compliance).

### Future Roadmap:
- Integrate real-time scoring endpoints via REST API into enterprise CRM software (e.g., Salesforce Financial Services Cloud).
- Implement dynamic uplift modeling to identify customers who subscribe *only because* of marketing contact.
- Validate targeting rules via randomized A/B champion-challenger testing in live operations.

---

## 21. Conclusion
This project successfully establishes that retail banking direct marketing efficiency can be dramatically improved through customer intelligence and machine learning predictive analytics. By eliminating data leakage (`duration`), evaluating and appropriately omitting unnecessary synthetic sampling (SMOTE), and benchmarking four classification algorithms, XGBoost was established as the champion model (F1 = 0.6974, ROC-AUC = 0.7898). Paired with SHAP and LIME explainability, a 3-tier targeting strategy, and a four-page Power BI dashboard, the platform provides retail banks with an actionable roadmap to reduce wasted calls, respect customer time, and maximize term deposit acquisition.

---

## 22. References
1. Moro, S., Cortez, P., & Rita, P. (2014). *A data-driven approach to predict the success of bank telemarketing.* Decision Support Systems, 62, 22-31.
2. Chen, T., & Guestrin, C. (2016). *XGBoost: A scalable tree boosting system.* In Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining (pp. 785-794).
3. Lundberg, S. M., & Lee, S. I. (2017). *A unified approach to interpreting model predictions.* Advances in Neural Information Processing Systems, 30, 4765-4774.
4. Ribeiro, M. T., Singh, S., & Guestrin, C. (2016). *“Why should I trust you?” Explaining the predictions of any classifier.* In Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining (pp. 1135-1144).
5. Chawla, N. V., Bowyer, K. W., Hall, L. O., & Kegelmeyer, W. P. (2002). *SMOTE: Synthetic minority over-sampling technique.* Journal of Artificial Intelligence Research, 16, 321-357.
6. Breiman, L. (2001). *Random Forests.* Machine Learning, 45(1), 5-32.
7. Pedregosa, F., et al. (2011). *Scikit-learn: Machine learning in Python.* Journal of Machine Learning Research, 12, 2825-2830.

---

## 23. Appendix: Reproducibility & Execution Instructions
To reproduce all analytical findings, data transformations, and model evaluations:
1. Ensure Python 3.11+ is installed with `pandas`, `numpy`, `scikit-learn>=1.6.1`, `xgboost`, `shap`, `lime`, and `jupyter`.
2. Launch Jupyter Lab from the project root: `jupyter lab`.
3. Execute the six notebooks sequentially:
   - `notebooks/01_data_overview.ipynb`
   - `notebooks/02_data_cleaning.ipynb`
   - `notebooks/03_eda_customer_analysis.ipynb`
   - `notebooks/04_eda_campaign_analysis.ipynb`
   - `notebooks/05_predictive_modeling.ipynb`
   - `notebooks/06_business_insights.ipynb`
4. All intermediate artifacts, evaluation metrics, and figures are preserved in `outputs/` and `dashboard/`.
"""

# Save updated markdown report
with open('FINAL_PROJECT_REPORT.md', 'w', encoding='utf-8') as f:
    f.write(REPORT_MD)
print("Updated FINAL_PROJECT_REPORT.md")


# -------------------------------------------------------------
# 2. GENERATE DOCX FILE (Final_Project_Report_Source.docx)
# -------------------------------------------------------------
def generate_docx():
    doc = docx.Document()
    
    # Page setup - 1 inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
        
    # Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = p_title.add_run("Customer Intelligence & Risk Profiling Platform for Banking Analytics\n")
    run_title.font.name = 'Calibri'
    run_title.font.size = Pt(22)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D) # Navy
    
    run_sub = p_title.add_run("Academic Final Year Project Report — LCA3 End-Term Submission\n")
    run_sub.font.name = 'Calibri'
    run_sub.font.size = Pt(14)
    run_sub.font.italic = True
    run_sub.font.color.rgb = RGBColor(0x34, 0x98, 0xDB)
    
    p_meta = doc.add_paragraph()
    p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_meta = p_meta.add_run("Candidate: Anuja | B.Sc. Computer Science (Honours)\nMIT-World Peace University (MIT-WPU), Pune\nAcademic Year 2025–2026\n")
    r_meta.font.name = 'Calibri'
    r_meta.font.size = Pt(11)
    
    doc.add_paragraph().paragraph_format.space_after = Pt(12)
    
    # Process markdown lines into docx
    lines = REPORT_MD.split('\n')
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
            
        if line.startswith('# '):
            # Already handled title
            i += 1
            continue
        elif line.startswith('## '):
            heading_text = line.replace('## ', '')
            h = doc.add_heading(heading_text, level=1)
            h.paragraph_format.space_before = Pt(14)
            h.paragraph_format.space_after = Pt(6)
            for r in h.runs:
                r.font.name = 'Calibri'
                r.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)
        elif line.startswith('### '):
            heading_text = line.replace('### ', '')
            h = doc.add_heading(heading_text, level=2)
            h.paragraph_format.space_before = Pt(10)
            h.paragraph_format.space_after = Pt(4)
            for r in h.runs:
                r.font.name = 'Calibri'
                r.font.color.rgb = RGBColor(0x34, 0x98, 0xDB)
        elif line.startswith('|') and '|' in line[1:]:
            # Table detected
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                table_lines.append(lines[i].strip())
                i += 1
            
            # Parse table
            headers = [c.strip() for c in table_lines[0].split('|')[1:-1]]
            # Skip separator line
            data_rows = []
            for t_line in table_lines[2:]:
                cols = [c.strip() for c in t_line.split('|')[1:-1]]
                if cols:
                    data_rows.append(cols)
                    
            if headers and data_rows:
                tbl = doc.add_table(rows=len(data_rows)+1, cols=len(headers))
                tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
                # Header row
                hdr_cells = tbl.rows[0].cells
                for idx, text in enumerate(headers):
                    hdr_cells[idx].text = text
                    # Header formatting
                    for paragraph in hdr_cells[idx].paragraphs:
                        for run in paragraph.runs:
                            run.font.bold = True
                            run.font.name = 'Calibri'
                            run.font.size = Pt(9.5)
                            run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                    # Set navy background
                    tcPr = hdr_cells[idx]._element.get_or_add_tcPr()
                    shd = OxmlElement('w:shd')
                    shd.set(qn('w:val'), 'clear')
                    shd.set(qn('w:color'), 'auto')
                    shd.set(qn('w:fill'), '1B365D')
                    tcPr.append(shd)
                
                # Data rows
                for r_idx, row_data in enumerate(data_rows):
                    row_cells = tbl.rows[r_idx+1].cells
                    bg_color = 'F2F4F7' if r_idx % 2 == 1 else 'FFFFFF'
                    for c_idx, val in enumerate(row_data):
                        if c_idx < len(row_cells):
                            row_cells[c_idx].text = val.replace('**', '').replace('`', '')
                            for paragraph in row_cells[c_idx].paragraphs:
                                for run in paragraph.runs:
                                    run.font.name = 'Calibri'
                                    run.font.size = Pt(9)
                            tcPr = row_cells[c_idx]._element.get_or_add_tcPr()
                            shd = OxmlElement('w:shd')
                            shd.set(qn('w:val'), 'clear')
                            shd.set(qn('w:color'), 'auto')
                            shd.set(qn('w:fill'), bg_color)
                            tcPr.append(shd)
                doc.add_paragraph() # spacing
            continue
        elif line.startswith('- ') or line.startswith('* '):
            p = doc.add_paragraph(style='List Bullet')
            text = line[2:].replace('**', '').replace('`', '')
            p.add_run(text).font.name = 'Calibri'
            p.paragraph_format.space_after = Pt(2)
        elif line.startswith('1. ') or line.startswith('2. ') or line.startswith('3. ') or line.startswith('4. ') or line.startswith('5. ') or line.startswith('6. ') or line.startswith('7. '):
            p = doc.add_paragraph(style='List Number')
            text = line[3:].replace('**', '').replace('`', '')
            p.add_run(text).font.name = 'Calibri'
            p.paragraph_format.space_after = Pt(2)
        elif line.startswith('> '):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.4)
            p.paragraph_format.right_indent = Inches(0.4)
            text = line[2:].replace('**', '').replace('*', '').replace('"', '')
            r = p.add_run('“' + text + '”')
            r.font.italic = True
            r.font.name = 'Calibri'
            r.font.size = Pt(10.5)
            r.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        elif line.startswith('```'):
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith('```'):
                code_lines.append(lines[i])
                i += 1
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.3)
            r = p.add_run('\n'.join(code_lines))
            r.font.name = 'Consolas'
            r.font.size = Pt(8.5)
        else:
            p = doc.add_paragraph()
            text = line.replace('**', '').replace('`', '')
            p.add_run(text).font.name = 'Calibri'
            p.paragraph_format.space_after = Pt(4)
            
        i += 1
        
    doc.save("Final_Project_Report_Source.docx")
    print("SUCCESS: Generated Final_Project_Report_Source.docx")

generate_docx()


# -------------------------------------------------------------
# 3. GENERATE STYLED HTML AND COMPILE TO PDF VIA HEADLESS EDGE
# -------------------------------------------------------------
def generate_pdf():
    # Convert markdown to html with extensions
    html_body = markdown.markdown(REPORT_MD, extensions=['tables', 'fenced_code'])
    
    html_doc = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Final Project Report — Customer Intelligence & Risk Profiling Platform</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 20mm 18mm 20mm 18mm;
    @bottom-right {{
      content: counter(page);
    }}
  }}
  body {{
    font-family: 'Segoe UI', Calibri, Arial, sans-serif;
    color: #2D3748;
    line-height: 1.55;
    font-size: 10pt;
  }}
  h1 {{
    color: #1B365D;
    font-size: 20pt;
    text-align: center;
    margin-bottom: 4px;
    border-bottom: 2px solid #1B365D;
    padding-bottom: 10px;
  }}
  h2 {{
    color: #1B365D;
    font-size: 13pt;
    border-bottom: 1.5px solid #E2E8F0;
    padding-bottom: 4px;
    margin-top: 18px;
    margin-bottom: 8px;
    page-break-after: avoid;
  }}
  h3 {{
    color: #2B6CB0;
    font-size: 11pt;
    margin-top: 12px;
    margin-bottom: 4px;
    page-break-after: avoid;
  }}
  p {{
    margin-top: 4px;
    margin-bottom: 6px;
    text-align: justify;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 10px 0;
    font-size: 8.5pt;
    page-break-inside: avoid;
  }}
  th {{
    background-color: #1B365D;
    color: #FFFFFF;
    font-weight: 600;
    text-align: left;
    padding: 6px 8px;
    border: 1px solid #1B365D;
  }}
  td {{
    padding: 5px 8px;
    border: 1px solid #CBD5E0;
  }}
  tr:nth-child(even) {{
    background-color: #F7FAFC;
  }}
  blockquote {{
    border-left: 3.5px solid #3182CE;
    background-color: #EBF8FF;
    margin: 10px 0;
    padding: 8px 12px;
    font-style: italic;
    color: #2C5282;
  }}
  pre, code {{
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 8pt;
    background-color: #EDF2F7;
    border-radius: 3px;
  }}
  pre {{
    padding: 8px;
    white-space: pre-wrap;
    border: 1px solid #E2E8F0;
  }}
  ul, ol {{
    margin-top: 4px;
    margin-bottom: 6px;
    padding-left: 20px;
  }}
  li {{
    margin-bottom: 2px;
  }}
  hr {{
    border: none;
    border-top: 1px solid #E2E8F0;
    margin: 14px 0;
  }}
</style>
</head>
<body>
{html_body}
</body>
</html>
"""
    with open("report_printable.html", "w", encoding="utf-8") as f:
        f.write(html_doc)
        
    edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    curr_dir = os.getcwd()
    html_full_path = os.path.join(curr_dir, "report_printable.html")
    pdf_full_path = os.path.join(curr_dir, "Final_Project_Report.pdf")
    
    cmd = [
        edge_path,
        "--headless",
        "--disable-gpu",
        "--run-all-compositor-stages-before-draw",
        f"--print-to-pdf={pdf_full_path}",
        "--no-pdf-header-footer",
        html_full_path
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if os.path.exists(pdf_full_path):
        size_kb = os.path.getsize(pdf_full_path) / 1024
        print(f"SUCCESS: Generated Final_Project_Report.pdf ({size_kb:.1f} KB)")
    else:
        print("Edge PDF generation output:", res.stdout, res.stderr)

generate_pdf()
