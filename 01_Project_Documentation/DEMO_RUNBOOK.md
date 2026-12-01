# DEMO RUNBOOK — Step-by-Step Demonstration Guide
## Customer Intelligence & Risk Profiling Platform for Banking Analytics
### MIT-WPU B.Sc. CS (Hons) — LCA3 End-Term

---

## PRE-DEMO CHECKLIST (Before Meeting the Professor)

- [ ] Laptop is fully charged or plugged in
- [ ] Project folder exists at: `c:\Users\anuja\OneDrive\Desktop\Customer_Intelligence_Risk_Profiling`
- [ ] `bank.csv` is present in the project root
- [ ] All 6 notebooks are present in `notebooks/`
- [ ] Python is accessible from the terminal (`python --version`)
- [ ] Jupyter is installed (`jupyter --version`)
- [ ] Key packages are installed: pandas, numpy, matplotlib, seaborn, scikit-learn, xgboost, lime
- [ ] PowerPoint presentation file `Final_Project_Presentation.pptx` is present
- [ ] Final project report `FINAL_PROJECT_REPORT.md` is present
- [ ] Dashboard CSV files are present in `dashboard/`
- [ ] Have `FINAL_VIVA_PREPARATION.md` open on phone or printed for quick reference
- [ ] Close all unnecessary applications to free memory

---

## STEP 1: PRE-RUN THE NOTEBOOKS (Do This The Night Before or Morning Of)

Open a terminal in the project folder and run:
```bash
cd "c:\Users\anuja\OneDrive\Desktop\Customer_Intelligence_Risk_Profiling"
jupyter lab
```

In Jupyter Lab, run each notebook in order. This ensures all output cells, charts, and saved files are populated:

### Notebook 01: Data Overview
- Open `notebooks/01_data_overview.ipynb`
- Click **Kernel → Restart Kernel and Run All Cells**
- Wait for completion (~10 seconds)
- **What to verify:** Dataset shape shows 11,162 × 17, class balance shows 47.4% yes / 52.6% no

### Notebook 02: Data Cleaning
- Open `notebooks/02_data_cleaning.ipynb`
- Click **Kernel → Restart Kernel and Run All Cells**
- Wait for completion (~15 seconds)
- **What to verify:** Two output CSV files saved:
  - `outputs/df_clean_eda.csv` (for EDA notebooks)
  - `outputs/df_encoded_model.csv` (for modeling)

### Notebook 03: Customer EDA
- Open `notebooks/03_eda_customer_analysis.ipynb`
- Click **Kernel → Restart Kernel and Run All Cells**
- Wait for completion (~30 seconds)
- **What to verify:** Charts showing subscription rates by age, job, marital, education, balance, loans

### Notebook 04: Campaign EDA
- Open `notebooks/04_eda_campaign_analysis.ipynb`
- Click **Kernel → Restart Kernel and Run All Cells**
- Wait for completion (~20 seconds)
- **What to verify:** Campaign contact frequency chart, monthly patterns, poutcome analysis

### Notebook 05: Predictive Modeling
- Open `notebooks/05_predictive_modeling.ipynb`
- Click **Kernel → Restart Kernel and Run All Cells**
- Wait for completion (~2-5 minutes due to model training + SHAP)
- **What to verify:**
  - Model comparison table with all 4 models
  - XGBoost shows best F1 (≈0.6974) and ROC-AUC (≈0.7898)
  - ROC curves plotted
  - Confusion matrices displayed
  - SHAP bar chart and beeswarm plot generated
  - LIME explanation for Example A and B displayed
- **⚠️ IF SHAP FAILS** with "DLL load failed": The SHAP results are already saved in `outputs/model_results/shap_feature_importance.csv`. Show the saved file and explain the Windows security issue prevents live SHAP execution but results were previously generated and verified.

### Notebook 06: Business Insights
- Open `notebooks/06_business_insights.ipynb`
- Click **Kernel → Restart Kernel and Run All Cells**
- Wait for completion (~10 seconds)
- **What to verify:** Business recommendations, targeting tiers, key numbers summary

---

## STEP 2: DEMONSTRATION FLOW (During the Meeting)

### Phase 1 — Project Introduction (2-3 minutes)
1. **Open the PowerPoint presentation** (`Final_Project_Presentation.pptx`)
2. Walk through slides 1-4: Title, Problem Statement, Business Relevance, Objectives
3. Keep it brief: "Banks call people randomly. We help them call the right people."

### Phase 2 — Show the Data (2 minutes)
1. Switch to **Notebook 01** (already run, output visible)
2. Show: dataset shape (11,162 × 17)
3. Show: class distribution (47.4% yes / 52.6% no)
4. Say: *"The classes are balanced, so we did not need SMOTE"*
5. Point out: *"Duration is in the dataset but we excluded it from models because of data leakage"*

### Phase 3 — Show Key EDA Charts (3-4 minutes)
1. Switch to **Notebook 03** — scroll to key charts:
   - Subscription rate by job (highlight retirees 66.3%, students 74.7%)
   - Subscription rate by age group (highlight Elder 80.6% U-curve)
   - Balance comparison (subscribers avg €1,804 vs €1,280)
2. Switch to **Notebook 04** — scroll to:
   - Contact frequency chart (say: *"After 4 calls, returns drop sharply"*)
   - Monthly pattern (say: *"May has most calls but worst conversion"*)
   - poutcome chart (say: *"Previous subscribers convert at 91.3%"*)

### Phase 4 — Show Model Results (3-4 minutes)
1. Switch to **Notebook 05** — scroll to:
   - Model comparison table — point to XGBoost having best F1 and AUC
   - ROC curves — show XGBoost curve is highest
   - Confusion matrix — explain TP, TN, FP, FN in banking terms
   - Say: *"We used F1 as our primary metric because it balances precision and recall. In banking, both wasting calls and missing customers cost money."*

### Phase 5 — Show SHAP & LIME (2-3 minutes)
1. Scroll to SHAP section in **Notebook 05**:
   - Show bar chart: *"Month, prior success, and contact channel are the top factors"*
   - Show beeswarm plot: *"Red dots on the right mean high feature values push toward Yes"*
2. Scroll to LIME section:
   - Show Example A (predicted subscriber): explain the feature contributions
   - Say: *"SHAP shows the global picture. LIME explains individual customers."*

### Phase 6 — Business Recommendations (2 minutes)
1. Switch to **Notebook 06** or return to the PPT (slide 13)
2. Present the three-tier targeting strategy
3. Say: *"Instead of calling everyone, the bank should prioritize past subscribers, retirees, and high-balance customers, cap calls at 4, and shift budget to autumn months."*

### Phase 7 — Dashboard (1-2 minutes)
1. If Power BI Dashboard is built: open and show the 4 pages
2. If NOT built: open the `dashboard/` folder and show the 4 CSV files
3. Say: *"We prepared clean business-friendly datasets for a four-page Power BI dashboard covering customer overview, subscription analysis, campaign analysis, and model results."*

---

## STEP 3: ANSWERING QUESTIONS

Refer to `FINAL_VIVA_PREPARATION.md` for 35 prepared Q&As.

**Key tips:**
- Always give the Simple 20-Second Answer first
- If the professor asks for more detail, add the Technical Explanation
- If unsure about something, say: *"That is beyond the current scope of this project, but here is what I do know..."*
- Never make up an answer

---

## FALLBACK PLAN — If Live Demo Fails

### If Jupyter doesn't start:
- Show the PowerPoint presentation instead
- Show saved CSV results in `outputs/model_results/`
- Open notebooks in a text editor to show the code

### If Notebook 05 crashes (model training):
- Show the saved `outputs/model_results/model_comparison.csv`
- Show the saved `outputs/model_results/shap_feature_importance.csv`
- Say: *"The models were previously trained and verified. The results are saved here."*

### If SHAP crashes (DLL error):
- Show `outputs/model_results/shap_feature_importance.csv`
- Say: *"SHAP results were generated and saved previously. The Windows security policy on this machine blocks the live execution, but the analysis was completed."*

### If Power BI is not ready:
- Open the CSV files from `dashboard/` in Excel to show the clean data
- Open `dashboard/POWER_BI_DASHBOARD_SPECIFICATION.md` to show the design
- Say: *"The data preparation and dashboard specification are complete. The Power BI report follows this four-page structure."*

### If nothing works at all:
- Present the PowerPoint only
- Walk through the project report
- Show `bank.csv` in Excel and explain the analysis verbally
- Show saved result CSVs in `outputs/model_results/`

---

## FINAL CHECKLIST — Right Before Walking Into the Room

- [ ] Laptop open, fully charged
- [ ] Jupyter Lab running with all 6 notebooks already executed (green checkmarks)
- [ ] PowerPoint presentation open and ready
- [ ] `FINAL_VIVA_PREPARATION.md` accessible on phone
- [ ] Dashboard CSVs verified in `dashboard/` folder
- [ ] Know the 30-second introduction by heart
- [ ] Know: 11,162 rows, 47.4% yes, XGBoost best, F1 = 0.6974, AUC = 0.7898
- [ ] Know: SMOTE not needed, duration is leakage, 4-call cap
- [ ] Confident, prepared, and honest about limitations
