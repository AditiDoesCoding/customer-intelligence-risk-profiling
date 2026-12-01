# Customer Intelligence for Term-Deposit Campaigns

Final-year project, B.Sc. Computer Science (Honours), MIT-World Peace University (MIT-WPU), Pune. Academic year 2025–2026.

Banks often call customers one after another to sell a fixed-term deposit. This project scores each customer **before the call**, so a campaign team can call people who are more likely to subscribe and stop calling people who are not.

This is a **marketing conversion** model. It does not predict credit default, fraud, or churn.

**Dataset:** Portuguese retail bank marketing data (Moro, Cortez, and Rita, 2014), 11,162 customers, 16 raw fields, target `deposit` (yes / no). About 47.4% subscribed.

## Result

Four classifiers were trained on a stratified 80/20 split after removing call `duration` (that value is only known after the call, so using it would leak the outcome).

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.678 | 0.689 | 0.583 | 0.632 | 0.731 |
| Decision Tree (depth 5) | 0.669 | 0.821 | 0.385 | 0.524 | 0.732 |
| Random Forest | 0.715 | 0.754 | 0.591 | 0.662 | 0.777 |
| **XGBoost** | **0.738** | **0.772** | **0.636** | **0.697** | **0.790** |

XGBoost is the selected model. Decisions are explained with SHAP (which features matter overall) and LIME (why one customer was scored that way).

## What a campaign team can use

- Customers who already subscribed in a past campaign convert again at about **91%**.
- Students and retirees subscribe more often than middle-aged salaried customers.
- Conversion falls after repeated calls. The practical cap used here is **3–4 contacts**.
- May has the most calls and a weak conversion rate. March, September, and October convert better.
- Customers without a housing loan, and customers with a higher balance, are more receptive.

## What is in this repo

```
Customer_Intelligence_Risk_Profiling/
├── README.md
├── requirements.txt
├── 02_Data/
│   └── bank.csv
├── 03_Notebooks/
│   ├── original_notebooks/          # run these, in order
│   └── exported_html/               # already-run copies you can open in a browser
├── 04_Analysis_Outputs/
│   ├── df_clean_eda.csv
│   ├── df_encoded_model.csv
│   ├── figures/
│   └── model_results/
├── 05_PowerBI_Dashboard/
│   ├── CustomerIntelligence.pbix
│   ├── screenshots/
│   ├── supporting_data/
│   └── documentation/POWER_BI_DASHBOARD_SPECIFICATION.md
├── 06_Source_Code/                  # scripts that built the report and slides
├── 01_Project_Documentation/        # demo runbook and speaker notes
└── final_reports/
    ├── NEW_FINAL_PROJECT_REPORT.md
    ├── NEW_Final_Project_Report.pdf
    └── NEW_REPORT_AUDIT.md
```

## Run the analysis

Python 3.11 or newer. Tested with Python 3.13.

```bash
pip install -r requirements.txt
jupyter lab
```

Open the notebooks in `03_Notebooks/original_notebooks/` and run them in this order:

1. `01_data_overview.ipynb` — load `02_Data/bank.csv` and check quality
2. `02_data_cleaning.ipynb` — clean data and save the two modeling files
3. `03_eda_customer_analysis.ipynb` — who subscribes
4. `04_eda_campaign_analysis.ipynb` — when and how often to call
5. `05_predictive_modeling.ipynb` — four models, SHAP, and LIME
6. `06_business_insights.ipynb` — recommendations

Notebooks 03 through 06 read files written by notebook 02, so the order matters. Charts are saved under `04_Analysis_Outputs/figures/`. If you only want to read the work, open the HTML files in `03_Notebooks/exported_html/` or the PDF in `final_reports/`.

## Power BI

Open `05_PowerBI_Dashboard/CustomerIntelligence.pbix` in Power BI Desktop. The four CSV files in `supporting_data/` are the tables behind the dashboard. Page layout is written up in `documentation/POWER_BI_DASHBOARD_SPECIFICATION.md`.

## Design choices

| Choice | Why |
|---|---|
| `duration` kept out of every model | It is known only after the call ends |
| No SMOTE | The classes are already close to even (47.4% / 52.6%) |
| F1 and ROC-AUC used to pick the model | Accuracy alone hides a tree that is precise but misses most subscribers |
| SHAP and LIME | A campaign manager can see why a customer was scored, not only the score |

## Stack

Python, pandas, scikit-learn, XGBoost, SHAP, LIME, Matplotlib, Seaborn, Jupyter, Power BI.

## Dataset credit

S. Moro, P. Cortez, and P. Rita. "A Data-Driven Approach to Predict the Success of Bank Telemarketing." *Decision Support Systems*, 62:22–31, 2014. Public bank marketing dataset.

## License

Academic project for MIT-WPU. The analysis and write-up are the author's coursework. The source dataset remains under its original public-data terms.
