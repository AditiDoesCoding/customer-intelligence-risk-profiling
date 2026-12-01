# 📊 Power BI Dashboard Specification
## Customer Intelligence & Risk Profiling Platform for Banking Analytics

**Target Audience:** Bank Leadership, Marketing Campaign Managers, Academic Examiners (MIT-WPU B.Sc. CS Hons)  
**Data Sources:**
- `dashboard/banking_customers_powerbi.csv` (11,162 customer records, 25 business-friendly fields)
- `dashboard/model_comparison_powerbi.csv` (Verified metrics across 4 models)
- `dashboard/shap_feature_importance_powerbi.csv` (Empirical SHAP impact scores)
- `dashboard/segment_targeting_matrix_powerbi.csv` (Actionable segment targeting rules)

---

## 🎨 Global Theme & Layout Standards
- **Color Palette:**
  - Positive / Subscribed (`Yes`): Primary Green (`#2ECC71`)
  - Negative / Non-Subscribed (`No`): Primary Red / Coral (`#E74C3C`)
  - Neutral / Brand Accent: Banking Navy (`#1B365D`) & Slate Blue (`#3498DB`)
- **Global Filters (Header Filter Pane / Slicers on all pages):**
  - `Job` (Dropdown)
  - `Age_Group` (Tile / Button bar)
  - `Housing_Loan` (Yes / No)
  - `Personal_Loan` (Yes / No)

---

## 📄 Page 1: Customer Overview
**Central Business Question:** *Who are our bank customers, and what is their demographic and financial baseline?*

### 1. Top KPI Summary Cards
| KPI Card | Measure / Formula | Actual Dataset Value | Purpose |
|---|---|---|---|
| **Total Customers** | `COUNTROWS('banking_customers')` | **11,162** | Total cohort size |
| **Total Subscribers** | `CALCULATE(COUNTROWS('banking_customers'), 'banking_customers'[Subscribed_Deposit] = "Yes")` | **5,289** | Overall conversion count |
| **Overall Subscription Rate** | `DIVIDE([Total Subscribers], [Total Customers])` | **47.4%** | Baseline conversion rate |
| **Avg Yearly Balance** | `AVERAGE('banking_customers'[Yearly_Balance_EUR])` | **€1,528** | Cohort liquidity baseline |

### 2. Visualizations
- **Visual 1 (Donut Chart) — Class Distribution:**
  - *Legend:* `Subscribed_Deposit` (`Yes` vs. `No`)
  - *Values:* `COUNT('Customer_ID')` (5,289 Yes / 5,873 No)
  - *Insight Callout:* Demonstrates a balanced class distribution (~47.4% vs 52.6%), proving that SMOTE was evaluated and deliberately not required.
- **Visual 2 (Bar Chart) — Customer Distribution by Job Type:**
  - *Y-Axis:* `Job` (Management, Blue-Collar, Technician, Admin, Retired, etc.)
  - *X-Axis:* `Count of Customer_ID`
  - *Insight Callout:* Management (2,566) and Blue-collar (1,944) form the largest job categories.
- **Visual 3 (Column Chart) — Customers by Age Group:**
  - *X-Axis:* `Age_Group` (`Young (18-35)`, `Middle-aged (36-55)`, `Senior (56-70)`, `Elder (71+)`)
  - *Y-Axis:* `Count of Customer_ID`
  - *Insight Callout:* Middle-aged (5,307) and Young (4,371) constitute 86.7% of the customer base.
- **Visual 4 (Stacked Bar Chart) — Debt Profile (Housing vs Personal Loans):**
  - *Categories:* Housing Loan (`Yes`/`No`), Personal Loan (`Yes`/`No`)
  - *Values:* Percentage of Customers
  - *Insight Callout:* 47.3% hold housing loans; only 13.1% have personal loans.

### 3. Slicers / Interactive Filters
- Slicer: `Age_Group`
- Slicer: `Job`

---

## 📄 Page 2: Customer Subscription Analysis
**Central Business Question:** *Which customer characteristics are most strongly associated with subscribing to a term deposit?*

### 1. Top KPI Summary Cards
| KPI Card | Actual Dataset Value | Business Meaning |
|---|---|---|
| **Retired Subscription Rate** | **66.3%** | Highest-converting job category |
| **Elder (71+) Subscription Rate** | **80.6%** | Highest-converting age group |
| **Debt-Free Customer Rate** | **57.2%** | Subscription rate when holding zero loans |
| **Avg Balance (Subscribers)** | **€1,804** (vs €1,280 for non-subscribers) | +41% higher liquidity among subscribers |

### 2. Visualizations
- **Visual 1 (Horizontal Bar Chart) — Subscription Rate by Job:**
  - *Y-Axis:* `Job` sorted descending by Subscription Rate
  - *X-Axis:* `Average of Deposit_Binary` (Formatted as %)
  - *Data Labels:* Student (74.7%), Retired (66.3%), Unemployed (56.6%), Management (50.7%) vs Blue-collar (36.4%).
  - *Takeaway:* Students and retirees convert at twice the rate of blue-collar workers.
- **Visual 2 (Grouped Column Chart) — Subscription Rate by Age Group:**
  - *X-Axis:* `Age_Group`
  - *Y-Axis:* `Average of Deposit_Binary` (%)
  - *Data Labels:* Elder (80.6%), Young (51.5%), Senior (51.1%), Middle-aged (42.5%).
  - *Takeaway:* A U-shaped response curve: younger and elderly groups are far more receptive than middle-aged workers with family commitments.
- **Visual 3 (Line Chart) — Subscription Rate by Balance Tier:**
  - *X-Axis:* `Balance_Tier` (`Negative`, `Low (0-1K)`, `Moderate (1K-2.5K)`, `High (2.5K-5K)`, `Affluent (5K+)`)
  - *Y-Axis:* `Subscription Rate (%)`
  - *Takeaway:* Direct monotonic increase: conversion rises steadily from 38.6% (negative/low) to over 58.2% for affluent tiers.
- **Visual 4 (Matrix / Heatmap) — Debt Impact on Conversion:**
  - *Rows:* `Housing_Loan` (Yes / No)
  - *Columns:* `Personal_Loan` (Yes / No)
  - *Values:* `Subscription Rate (%)`
  - *Takeaway:* Debt-free customers convert at 57.2%, whereas dual-loan holders convert at only 29.8%.

### 3. Slicers / Interactive Filters
- Slicer: `Balance_Tier`
- Slicer: `Marital_Status`

---

## 📄 Page 3: Campaign Analysis
**Central Business Question:** *What campaign strategies, contact limits, and timings drive optimal conversion vs wasted calls?*

### 1. Top KPI Summary Cards
| KPI Card | Actual Dataset Value | Business Meaning |
|---|---|---|
| **Prior Success Conversion** | **91.3%** | Customers with previous campaign success |
| **Optimal Contact Cap** | **≤ 4 Contacts** | Max calls before severe diminishing returns |
| **Best Month (Conversion)** | **March (86.5%)** | Top seasonal response month |
| **Worst Month Efficiency** | **May (39.8%)** | Highest volume (2,824 calls), lowest return |

### 2. Visualizations
- **Visual 1 (Dual-Axis Combo Chart) — Call Volume vs Subscription Rate by Month:**
  - *X-Axis:* `Last_Contact_Month` (Sorted by calendar order Jan–Dec)
  - *Column Values (Left Y-Axis):* `Count of Customer_ID` (Call Volume)
  - *Line Values (Right Y-Axis):* `Subscription Rate (%)`
  - *Key Contrast:* May has 2,824 calls but only 39.8% conversion. March (86.5%), September (84.3%), and October (82.1%) show high yields on smaller, focused volumes.
- **Visual 2 (Line Chart) — Contact Frequency vs Diminishing Returns:**
  - *X-Axis:* `Campaign_Contacts` (1 to 15)
  - *Y-Axis:* `Subscription Rate (%)`
  - *Threshold Line:* Red reference line at 4 contacts
  - *Takeaway:* Contact 1 = 54.8% conversion; Contacts > 4 = drops to 34.2%. Repeated calls annoy customers and waste call-center budget.
- **Visual 3 (Clustered Column Chart) — Prior Campaign Outcome (`poutcome`):**
  - *X-Axis:* `Prior_Campaign_Outcome` (`Success`, `Failure`, `Other`, `No Prior Contact`)
  - *Y-Axis:* `Subscription Rate (%)`
  - *Takeaway:* Prior success converts at 91.3% vs 44.0% for first-time contacts. Retargeting past converters is the single highest ROI strategy.
- **Visual 4 (Bar Chart) — Channel Effectiveness:**
  - *Y-Axis:* `Contact_Channel` (`Cellular`, `Telephone`, `Unknown`)
  - *X-Axis:* `Subscription Rate (%)`
  - *Takeaway:* Cellular achieves 54.3% vs 22.6% for Unknown channels.

### 3. Slicers / Interactive Filters
- Slicer: `Last_Contact_Month`
- Slicer: `Contact_Frequency_Group`

---

## 📄 Page 4: Model Results & Explainability
**Central Business Question:** *How well do our predictive models perform, which model is best, and which features drive predictions?*

### 1. Top KPI Summary Cards (From Actual Evaluated Models)
| KPI Card | Model | Verified Metric | Business Impact |
|---|---|---|---|
| **Champion Model** | **XGBoost** | **F1 = 0.6974** | Best balance of finding subscribers without wasting calls |
| **ROC-AUC Score** | **XGBoost** | **0.7898** | Outstanding ranking capability (0.5 = random, 1.0 = perfect) |
| **Precision** | **XGBoost** | **77.2%** | Only 22.8% false calls (avoids call-center waste) |
| **Recall** | **XGBoost** | **63.6%** | Successfully captures nearly 2 out of 3 potential subscribers |

### 2. Visualizations
- **Visual 1 (Table Visual) — Full Model Evaluation Benchmark:**
  - *Data Source:* `model_comparison_powerbi.csv`
  - *Columns:* `Model`, `Accuracy`, `Precision`, `Recall`, `F1_Score`, `ROC_AUC`, `Model_Type`
  - *Exact Rows:*
    1. Logistic Regression: Acc 67.8% | Prec 68.9% | Rec 58.3% | F1 0.6315 | AUC 0.7313
    2. Decision Tree: Acc 66.9% | Prec 82.1% | Rec 38.5% | F1 0.5238 | AUC 0.7323
    3. Random Forest: Acc 71.5% | Prec 75.4% | Rec 59.1% | F1 0.6624 | AUC 0.7770
    4. **XGBoost (Champion)**: Acc 73.9% | Prec 77.2% | Rec 63.6% | **F1 0.6974** | **AUC 0.7898**
- **Visual 2 (Horizontal Tornado / Bar Chart) — SHAP Feature Importance (XGBoost):**
  - *Data Source:* `shap_feature_importance_powerbi.csv`
  - *Y-Axis:* `Business_Feature_Name` (Top 10 features)
  - *X-Axis:* `Mean_Absolute_SHAP`
  - *Ranking:*
    1. Month of Last Contact (0.3409)
    2. Prior Campaign Success (0.2698)
    3. Unknown Contact Channel (0.2364)
    4. Day of Month (0.2152)
    5. Account Balance (0.2080)
    6. Housing Loan Status (0.1742)
    7. Customer Age (0.1580)
    8. Contacts During Campaign (0.1415)
- **Visual 3 (Card Grid / Table) — Actionable Target Segment Matrix:**
  - *Data Source:* `segment_targeting_matrix_powerbi.csv`
  - *Columns:* `Priority_Tier`, `Segment_Name`, `Targeting_Rule`, `Subscription_Rate_Pct`, `Strategic_Action`
  - *Highlights:*
    - 🟢 **Tier 1 (High Priority):** Past Campaign Successes (91.3% response) & Retired/Seniors (66.3% response)
    - 🟡 **Tier 2 (Medium Priority):** Young Unencumbered Savers (62.1% response)
    - 🔴 **Tier 3 (Deprioritize):** Debt-Burdened Middle-Aged Workers (29.8% response)

### 3. Slicers / Interactive Filters
- Slicer: `Model`
- Slicer: `Priority_Tier`

---

## 🚀 How to Import & Build in Power BI Desktop (10-Minute Checklist)

### Step 1: Open Power BI Desktop and Load the 4 Datasets
1. Launch **Power BI Desktop** from your Windows Start Menu.
2. In the Home ribbon, click **Get Data** → **Text/CSV**.
3. Browse to `c:\Users\anuja\OneDrive\Desktop\Customer_Intelligence_Risk_Profiling\dashboard\` and load all four files:
   - `banking_customers_powerbi.csv` (Click **Load**)
   - `model_comparison_powerbi.csv` (Click **Load**)
   - `shap_feature_importance_powerbi.csv` (Click **Load**)
   - `segment_targeting_matrix_powerbi.csv` (Click **Load**)

### Step 2: Create the 3 Core DAX Measures
In the right-hand **Data** pane, right-click on `banking_customers_powerbi` → click **New measure**, and paste each measure:
1. **Total Customers**:
   ```DAX
   Total Customers = COUNTROWS('banking_customers_powerbi')
   ```
2. **Total Subscribers**:
   ```DAX
   Total Subscribers = CALCULATE(COUNTROWS('banking_customers_powerbi'), 'banking_customers_powerbi'[Subscribed_Deposit] = "Yes")
   ```
3. **Subscription Rate (%)**:
   ```DAX
   Subscription Rate = DIVIDE([Total Subscribers], [Total Customers], 0)
   ```
   *(Select this measure and click the `%` format button in the ribbon).*

### Step 3: Create the 4 Report Pages
- **Rename Page 1 to "Customer Overview"**:
  - Add 4 Card visuals at the top for: `Total Customers`, `Total Subscribers`, `Subscription Rate`, and `Average Yearly Balance`.
  - Add a Donut Chart: Legend = `Subscribed_Deposit`, Values = `Customer_ID` (Count).
  - Add a Clustered Column Chart: X-axis = `Age_Group`, Y-axis = `Customer_ID` (Count).
  - Add a Clustered Bar Chart: Y-axis = `Job`, X-axis = `Customer_ID` (Count).
  - Add a Slicer: Field = `Age_Group`.
- **Add Page 2: "Subscription Analysis"**:
  - Add Clustered Bar Chart: Y-axis = `Job`, X-axis = `Subscription Rate` (Sort descending).
  - Add Clustered Column Chart: X-axis = `Age_Group`, Y-axis = `Subscription Rate`.
  - Add Clustered Column Chart: X-axis = `Balance_Tier`, Y-axis = `Subscription Rate`.
  - Add Matrix visual: Rows = `Housing_Loan`, Columns = `Personal_Loan`, Values = `Subscription Rate`.
- **Add Page 3: "Campaign Analysis"**:
  - Add Line & Clustered Column Chart: X-axis = `Last_Contact_Month`, Column values = `Customer_ID` (Count), Line values = `Subscription Rate`.
  - Add Line Chart: X-axis = `Campaign_Contacts` (filtered to 1-10), Y-axis = `Subscription Rate`.
  - Add Clustered Bar Chart: Y-axis = `Prior_Campaign_Outcome`, X-axis = `Subscription Rate`.
  - Add Clustered Bar Chart: Y-axis = `Contact_Channel`, X-axis = `Subscription Rate`.
- **Add Page 4: "Model Results & Explainability"**:
  - Add a Table visual from `model_comparison_powerbi`: Fields = `Model`, `Accuracy`, `Precision`, `Recall`, `F1_Score`, `ROC_AUC`.
  - Add a Clustered Bar Chart from `shap_feature_importance_powerbi`: Y-axis = `Business_Feature_Name`, X-axis = `Mean_Absolute_SHAP` (Sort descending).
  - Add a Table visual from `segment_targeting_matrix_powerbi`: Fields = `Priority_Tier`, `Segment_Name`, `Targeting_Rule`, `Subscription_Rate_Pct`, `Strategic_Action`.

### Step 4: Save the Report
Click **File → Save As**, name the file `banking_dashboard.pbix` and save it directly in `c:\Users\anuja\OneDrive\Desktop\Customer_Intelligence_Risk_Profiling\dashboard\`.
