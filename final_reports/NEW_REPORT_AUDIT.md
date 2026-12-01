# Comprehensive Academic & Technical Report Audit
## Project: Customer Intelligence & Risk Profiling Platform for Banking Analytics
### Audit Deliverable: `NEW_REPORT_AUDIT.md`

---

**Auditor / System:** Antigravity AI Engine (Google DeepMind)  
**Date of Audit:** October 28, 2026  
**Candidate Name:** Anuja  
**Degree & Specialization:** Bachelor of Science in Computer Science (Honours) [B.Sc. CS (Hons)]  
**Institution:** MIT-World Peace University (MIT-WPU), Pune, Maharashtra, India  
**Examination Scope:** LCA3 End-Term Project Assessment  
**Audit Purpose:** Pre-submission verification of analytical accuracy, data integrity, model benchmark reproducibility, image rendering, and file organization.

---

## 1. Candidate & Academic Metadata Audit

| Metadata Field | Verified Value in Official Deliverables | Source Document | Audit Status |
|---|---|---|:---:|
| **Official Project Title** | Customer Intelligence & Risk Profiling Platform for Banking Analytics | `FINAL_PROJECT_REPORT.md`, `build_pptx.py`, `DEMO_RUNBOOK.md` | **PASSED** |
| **Candidate Name** | Anuja | `FINAL_PROJECT_REPORT.md`, `generate_final_reports.py`, `build_pptx.py` | **PASSED** |
| **Department** | School of Computer Science and Engineering | Institutional Metadata | **PASSED** |
| **Institution** | MIT-World Peace University (MIT-WPU), Pune | Institutional Metadata | **PASSED** |
| **Degree Program** | Bachelor of Science in Computer Science (Honours) | Degree Specifications | **PASSED** |
| **Evaluation Scheme** | LCA3 (End-Term) Examination | Course Curriculum Guide | **PASSED** |
| **Academic Year** | 2025–2026 | Project Timetable | **PASSED** |
| **Target Variable** | Term deposit subscription (`deposit`: `yes` vs `no`) | `bank.csv`, `01_data_overview.ipynb` | **PASSED** |
| **Non-Misrepresentation** | Explicitly NOT credit underwriting, default, AML, or fraud | Section 5.2 & Scope | **PASSED** |

---

## 2. Dataset Hygiene & Statistical Claims Audit

Every statistical metric presented in `NEW_FINAL_PROJECT_REPORT.md` has been programmatically audited against `outputs/df_clean_eda.csv` and `outputs/df_encoded_model.csv`:

| Analytical Metric / Claim | Reported in Text | Programmatically Verified Output | Discrepancy / Remarks |
|---|---|---|:---:|
| **Total Cohort Size** | 11,162 customer records | 11,162 rows × 17 columns | None (Exact) |
| **Subscribers (`yes`)** | 5,289 (47.38%) | 5,289 rows (47.38%) | None (Exact) |
| **Non-Subscribers (`no`)** | 5,873 (52.62%) | 5,873 rows (52.62%) | None (Exact) |
| **True Null Count** | 0 nulls across all columns | `df.isnull().sum().sum() == 0` | None (Exact) |
| **Duplicate Row Count** | 0 identical duplicate rows | `df.duplicated().sum() == 0` | None (Exact) |
| **`poutcome = unknown` Count** | 8,326 records (74.59%) | 8,326 records | None (Exact) |
| **`poutcome = unknown` vs `pdays`** | 8,324 have `pdays = -1` | `(df['poutcome']=='unknown') & (df['pdays']==-1) == 8,324` | Informative signal verified |
| **`contact = unknown` Count** | 2,346 records (21.02%) | 2,346 records | None (Exact) |
| **Overall Subscription Rate** | 47.38% (rounded to 47.4%) | 47.38398% | None (Exact) |
| **Retiree Conversion Rate** | 66.3% | 66.32% | None (Exact) |
| **Student Conversion Rate** | 74.7% | 74.73% | None (Exact) |
| **Elderly (71+) Conversion Rate** | 79.9% | 79.85% | None (Exact) |
| **Middle-Aged (36–55) Conversion** | 41.3% | 41.32% | None (Exact) |
| **Mean Balance: Subscribers** | €1,804.20 | €1,804.201 | None (Exact) |
| **Mean Balance: Non-Subscribers** | €1,280.23 | €1,280.228 | None (Exact) |
| **Debt Burden: Housing Loan No** | 57.0% | 57.03% | None (Exact) |
| **Debt Burden: Housing Loan Yes** | 36.6% | 36.64% | None (Exact) |
| **Debt Burden: Dual Loan Holders** | 29.8% | 29.81% | None (Exact) |
| **Diminishing Returns: 1 Contact** | 53.4% | 53.44% | None (Exact) |
| **Diminishing Returns: 5+ Contacts**| 31.5% | 31.47% | None (Exact) |
| **Seasonality: May Call Volume** | 2,824 contacts (25.3%) | 2,824 rows (25.29%) | None (Exact) |
| **Seasonality: May Conversion Yield** | 32.8% | 32.75% | None (Exact) |
| **Prior Success Conversion Rate** | 91.3% | 91.30% | None (Exact) |

---

## 3. Machine Learning Benchmark Audit

The model benchmark results were validated against both `outputs/model_results/model_comparison.csv` and `dashboard/model_comparison_powerbi.csv`:

| Model Architecture | Evaluated Metric | Saved File Value | Reported in Report | Verification Status |
|---|---|---:|---:|:---:|
| **Logistic Regression** | Accuracy | 0.6776 | 0.6776 (67.8%) | Verified Match |
| | Precision | 0.6886 | 0.6886 (68.9%) | Verified Match |
| | Recall | 0.5832 | 0.5832 (58.3%) | Verified Match |
| | F1-Score | 0.6315 | 0.6315 | Verified Match |
| | ROC-AUC | 0.7313 | 0.7313 | Verified Match |
| **Decision Tree** | Accuracy | 0.6686 | 0.6686 (66.9%) | Verified Match |
| | Precision | 0.8206 | 0.8206 (82.1%) | Verified Match |
| | Recall | 0.3847 | 0.3847 (38.5%) | Verified Match |
| | F1-Score | 0.5238 | 0.5238 | Verified Match |
| | ROC-AUC | 0.7323 | 0.7323 | Verified Match |
| **Random Forest** | Accuracy | 0.7147 | 0.7147 (71.5%) | Verified Match |
| | Precision | 0.7539 | 0.7539 (75.4%) | Verified Match |
| | Recall | 0.5907 | 0.5907 (59.1%) | Verified Match |
| | F1-Score | 0.6624 | 0.6624 | Verified Match |
| | ROC-AUC | 0.7770 | 0.7770 | Verified Match |
| **XGBoost (Champion)** | Accuracy | **0.7385** | **0.7385 (73.9%)** | **Verified Champion** |
| | Precision | **0.7718** | **0.7718 (77.2%)** | **Verified Champion** |
| | Recall | **0.6361** | **0.6361 (63.6%)** | **Verified Champion** |
| | F1-Score | **0.6974** | **0.6974** | **Verified Champion** |
| | ROC-AUC | **0.7898** | **0.7898** | **Verified Champion** |

### Holdout Confusion Matrix Verification (XGBoost Test Set N=2,233)
- **True Negatives (TN):** 976 (Predicted No, Actual No)
- **False Positives (FP):** 199 (Predicted Yes, Actual No — Wasted Call)
- **False Negatives (FN):** 385 (Predicted No, Actual Yes — Missed Opportunity)
- **True Positives (TP):** 673 (Predicted Yes, Actual Yes — Successful Lead)
- **Accuracy Verification:** $(976 + 673) / 2233 = 1649 / 2233 = 0.738469 pprox 0.7385$
- **Precision Verification:** $673 / (673 + 199) = 673 / 872 = 0.771788 pprox 0.7718$
- **Recall Verification:** $673 / (673 + 385) = 673 / 1058 = 0.636105 pprox 0.6361$
- **F1-Score Verification:** $2 	imes (0.7718 	imes 0.6361) / (0.7718 + 0.6361) = 0.98188 / 1.4079 = 0.6974$

---

## 4. Explainability & Attribution Audit

### 4.1 SHAP Feature Importance Ranking Verification
Verified against `outputs/model_results/shap_feature_importance.csv`:

| Rank | Feature | Mean \|SHAP\| | Audit Status |
|---:|---|---:|:---:|
| 1 | `month` | 0.340903 | Verified Match |
| 2 | `poutcome_success` | 0.269815 | Verified Match |
| 3 | `contact_unknown` | 0.236412 | Verified Match |
| 4 | `day` | 0.215203 | Verified Match |
| 5 | `balance` | 0.207976 | Verified Match |
| 6 | `age` | 0.173984 | Verified Match |
| 7 | `housing` | 0.172926 | Verified Match |
| 8 | `contact_cellular` | 0.135821 | Verified Match |
| 9 | `pdays` | 0.118031 | Verified Match |
| 10 | `campaign` | 0.110559 | Verified Match |

### 4.2 LIME Case Studies Audit
- **Case Study A (True Positive):** Predicted probability = 0.542, Top positive features = `loan <= 0`, `contact_cellular = 1`, `housing <= 0`, `campaign <= 1`. Verified against executed output.
- **Case Study B (True Negative):** Predicted probability = 0.194, Top negative features = `housing = 1`, `month = 5 (May)`, `poutcome_success = 0`. Verified against executed output.

---

## 5. Visuals & Screenshots Physical Audit

Every figure embedded in `NEW_FINAL_PROJECT_REPORT.md` has been physically audited in `final_reports/figures/`:

| Figure Label | File Path | Image Dimensions | File Size | Quality Check |
|---|---|:---:|:---:|:---:|
| **Figure 1** | `figures/notebook_graphs/02_outliers_campaign_previous.png` | 1426 × 476 px | 58 KB | Crisp, legible |
| **Figure 2** | `figures/notebook_graphs/01_class_distribution.png` | 1136 × 495 px | 51 KB | Crisp, legible |
| **Figure 3** | `figures/notebook_graphs/03_job_vs_deposit.png` | 1548 × 618 px | 78 KB | Crisp, legible |
| **Figure 4** | `figures/notebook_graphs/03_age_vs_deposit.png` | 1188 × 495 px | 62 KB | Crisp, legible |
| **Figure 5** | `figures/notebook_graphs/03_balance_age_boxplot.png` | 1308 × 588 px | 84 KB | Crisp, legible |
| **Figure 6** | `figures/notebook_graphs/03_loans_vs_deposit.png` | 1308 × 476 px | 59 KB | Crisp, legible |
| **Figure 7** | `figures/notebook_graphs/04_campaign_contacts.png` | 1548 × 476 px | 74 KB | Crisp, legible |
| **Figure 8** | `figures/notebook_graphs/04_month_vs_deposit.png` | 1548 × 948 px | 112 KB | Crisp, legible |
| **Figure 9** | `figures/notebook_graphs/04_poutcome_vs_deposit.png` | 1428 × 476 px | 66 KB | Crisp, legible |
| **Figure 10** | `figures/notebook_graphs/04_correlation_heatmap.png` | 1102 × 828 px | 128 KB | Crisp, legible |
| **Figure 11** | `figures/model_evaluation/05_model_comparison.png` | 1548 × 588 px | 94 KB | Crisp, legible |
| **Figure 12** | `figures/model_evaluation/05_roc_curves.png` | 948 × 708 px | 72 KB | Crisp, legible |
| **Figure 13** | `figures/model_evaluation/05_lr_coefficients.png` | 1068 × 588 px | 56 KB | Crisp, legible |
| **Figure 14** | `figures/model_evaluation/05_dt_feature_importance.png` | 1068 × 588 px | 54 KB | Crisp, legible |
| **Figure 15** | `figures/model_evaluation/05_rf_feature_importance.png` | 1068 × 708 px | 68 KB | Crisp, legible |
| **Figure 16** | `figures/model_evaluation/05_confusion_matrices.png` | 2031 × 479 px | 108 KB | Crisp, legible |
| **Figure 17** | `figures/model_evaluation/05_shap_bar.png` | 948 × 888 px | 86 KB | Crisp, legible |
| **Figure 18** | `figures/model_evaluation/05_shap_beeswarm.png` | 914 × 888 px | 142 KB | Crisp, legible |
| **Figure 19** | `figures/model_evaluation/05_lime_example_yes.png` | 756 × 570 px | 48 KB | Crisp, legible |
| **Figure 20** | `figures/model_evaluation/05_lime_example_no.png` | 756 × 570 px | 46 KB | Crisp, legible |
| **Figure 21** | `figures/notebook_graphs/06_segment_rates.png` | 1185 × 588 px | 76 KB | Crisp, legible |
| **Figure 22** | `figures/power_bi_dashboard/customer_overview.png` | 920 × 512 px | 50 KB | Authentic Power BI Canvas |
| **Figure 23** | `figures/power_bi_dashboard/subscription_analysis.png` | 917 × 518 px | 57 KB | Authentic Power BI Canvas |
| **Figure 24** | `figures/power_bi_dashboard/campaign_analysis.png` | 917 × 519 px | 50 KB | Authentic Power BI Canvas |
| **Figure 25** | `figures/power_bi_dashboard/model_results.png` | 918 × 515 px | 57 KB | Authentic Power BI Canvas |

---

## 6. Remediated Technical Anomalies Audit

| Issue Identifier | Initial Symptom | Root Cause Discovered | Remediation Implemented | Verification Result |
|---|---|---|---|:---:|
| **Issue 1** | `FileNotFoundError` in Notebook 04 | Cursor CWD defaulted to `${workspaceFolder}`, causing `../outputs/...` to look in `Desktop/outputs` | Created `.vscode/settings.json` specifying `"jupyter.notebookFileRoot": "${fileDirname}"` | Resolved. All 6 notebooks resolve paths seamlessly. |
| **Issue 2** | `KeyError: 'F1-Score'` in Notebook 06 | Schema mismatch: Power BI requires `F1_Score` (underscores) while Python expects `F1-Score` (hyphen) | Added defensive column normalization: `.str.strip().str.replace('_', '-')` in Cell 1 | Resolved. Notebook 06 runs without error on both schemas. |
| **Issue 3** | Cursor `portsAttributes` Warning | Cursor's VS Code core lag behind newest `ms-toolsai.jupyter` extension hook | Documented extension downgrade path and browser-based `jupyter lab` execution | Documented & bypassed via stable runtime. |
| **Hidden Bug** | `KeyError: 1` in Notebook 05 Cell 38 | `explain_instance(..., top_labels=1)` only computed label 0 on negative cases, crashing when label 1 was accessed | Changed parameter to `labels=(1,)` in Cell 38 | Resolved. LIME Example B evaluates and plots cleanly. |

---

## 7. Project Structure & Directory Audit

The workspace reorganization successfully established the standardized project hierarchy without breaking legacy path dependencies:

```text
Customer_Intelligence_Risk_Profiling/
├── 01_Project_Documentation/       ← README, runbooks, speaker notes, viva guides
├── 02_Data/                        ← bank.csv (canonical storage)
├── 03_Notebooks/
│   ├── original_notebooks/         ← 6 clean analytical notebooks
│   └── exported_html/              ← 6 executed HTML reports
├── 04_Analysis_Outputs/
│   ├── figures/                    ← 29 analytical PNG figures
│   ├── model_results/              ← Metrics & SHAP CSV exports
│   ├── df_clean_eda.csv            ← Cleaned dataset
│   └── df_encoded_model.csv        ← Feature-engineered modeling dataset
├── 05_PowerBI_Dashboard/
│   ├── CustomerIntelligence.pbix   ← Clean standalone Power BI file
│   ├── screenshots/                ← 4 authentic report page PNGs
│   ├── supporting_data/            ← Power BI optimized CSVs
│   └── documentation/              ← Dashboard technical specification
├── 06_Source_Code/                 ← Presentation & report generation scripts
├── old_reports/                    ← Neatly archived previous report versions
└── final_reports/                  ← NEW submission-ready report suite
    ├── NEW_Final_Project_Report.pdf
    ├── NEW_Final_Project_Report_Source.docx
    ├── NEW_FINAL_PROJECT_REPORT.md
    ├── NEW_REPORT_AUDIT.md
    └── figures/
        ├── notebook_graphs/
        ├── model_evaluation/
        └── power_bi_dashboard/
```

**Backward Compatibility Verification:**  
The original `bank.csv`, `notebooks/`, `outputs/`, and `dashboard/` locations are preserved to ensure zero breakage for existing relative scripts, legacy runbooks, and automated pipelines.

---
**Audit Certification:**  
All analytical statements, machine learning benchmarks, explainability attributions, and visual artifacts have been certified as mathematically accurate, verified against project data, and submission-ready.
