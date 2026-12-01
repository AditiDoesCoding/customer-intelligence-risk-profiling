"""
generate_slides_html_and_pdf.py
Creates an interactive HTML slide deck and compiles it to a widescreen 16:9 PDF
"""

import os
import subprocess

SLIDES = [
    {
        "num": 1,
        "category": "ACADEMIC FINAL YEAR PROJECT | LCA3 END-TERM SUBMISSION",
        "title": "Customer Intelligence & Risk Profiling Platform for Banking Analytics",
        "subtitle": "Predictive Lead Scoring & Explainable Customer Analytics for Term Deposit Acquisition",
        "content": """
        <div style="margin-top: 40px; text-align: center;">
            <div style="display: inline-block; background: #F8FAFC; border: 1.5px solid #D9E2EC; border-radius: 10px; padding: 25px 40px; text-align: left; max-width: 700px;">
                <p style="margin: 8px 0; font-size: 16pt; color: #1B365D;"><strong>Candidate:</strong> Anuja</p>
                <p style="margin: 8px 0; font-size: 15pt; color: #333;"><strong>Degree:</strong> Bachelor of Science in Computer Science (Honours)</p>
                <p style="margin: 8px 0; font-size: 15pt; color: #333;"><strong>Institution:</strong> MIT-World Peace University (MIT-WPU), Pune</p>
                <p style="margin: 8px 0; font-size: 15pt; color: #333;"><strong>Academic Year:</strong> 2025–2026</p>
                <p style="margin: 8px 0; font-size: 14pt; color: #2B6CB0;"><strong>Domain:</strong> Business Analytics & Customer Intelligence (with Supporting Machine Learning)</p>
            </div>
        </div>
        """
    },
    {
        "num": 2,
        "category": "BACKGROUND & MOTIVATION",
        "title": "Business Problem: Inefficiency of Random Calling",
        "subtitle": "Traditional telemarketing campaigns waste resources and alienate viable banking clients",
        "content": """
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
            <div style="background: #FDEDEC; border: 1.5px solid #F5C6CB; border-radius: 8px; padding: 20px;">
                <h3 style="color: #C0392B; margin-top: 0;">Traditional Campaign Dilemma</h3>
                <ul style="font-size: 14pt; line-height: 1.6; color: #333;">
                    <li>Banks conduct mass telephone outreach using broad demographic filters</li>
                    <li>Calls are initiated blindly without pre-contact subscription propensity scoring</li>
                    <li><strong>Low Conversion Rates:</strong> Over 50% of contacted prospects reject the offer</li>
                    <li><strong>Escalated Operational Costs:</strong> Telephony charges and thousands of wasted agent hours</li>
                    <li><strong>Customer Fatigue:</strong> Unsolicited sales calls damage brand goodwill</li>
                </ul>
            </div>
            <div style="background: #EAF7EE; border: 1.5px solid #C3E6CB; border-radius: 8px; padding: 20px;">
                <h3 style="color: #27AE60; margin-top: 0;">Data-Driven Intelligence Solution</h3>
                <ul style="font-size: 14pt; line-height: 1.6; color: #333;">
                    <li>Leverage customer profile, financial liquidity, and campaign history</li>
                    <li>Train machine learning classifiers to score subscription likelihood <strong>before dialing</strong></li>
                    <li>Rank-order outbound lists to contact only high-propensity customer deciles</li>
                    <li>Shift operations from indiscriminate calling to targeted customer engagement</li>
                    <li>Deliver explainable rules and interactive executive dashboards</li>
                </ul>
            </div>
        </div>
        """
    },
    {
        "num": 3,
        "category": "COMMERCIAL & ACADEMIC VALUE",
        "title": "Why This Problem Matters to Modern Banks",
        "subtitle": "Direct marketing is a major bank operating expenditure requiring strategic optimization",
        "content": """
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
            <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 18px;">
                <h4 style="color: #1B365D; margin: 0 0 8px 0; font-size: 15pt;">1. Direct Cost Reduction</h4>
                <p style="font-size: 13pt; margin: 0; color: #444;">Every outbound phone call consumes 3–10 minutes of dedicated agent time. Eliminating calls to cold prospects saves hundreds of call-center hours monthly.</p>
            </div>
            <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 18px;">
                <h4 style="color: #1B365D; margin: 0 0 8px 0; font-size: 15pt;">2. Preservation of Client Goodwill</h4>
                <p style="font-size: 13pt; margin: 0; color: #444;">Excessive, irrelevant sales calls trigger customer churn. Predictive targeting ensures outreach is directed to customers who genuinely benefit from term deposits.</p>
            </div>
            <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 18px;">
                <h4 style="color: #1B365D; margin: 0 0 8px 0; font-size: 15pt;">3. Conversion Rate Enhancement</h4>
                <p style="font-size: 13pt; margin: 0; color: #444;">Moving from random baseline conversion (~47%) to model-prioritized segments (>80% in top tiers) dramatically increases campaign ROI.</p>
            </div>
            <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 18px;">
                <h4 style="color: #1B365D; margin: 0 0 8px 0; font-size: 15pt;">4. Bridging ML to Business Strategy</h4>
                <p style="font-size: 13pt; margin: 0; color: #444;">Algorithms alone do not solve problems. Combining predictive models with SHAP/LIME explainability and Power BI dashboards enables frontline action.</p>
            </div>
        </div>
        """
    },
    {
        "num": 4,
        "category": "PROJECT DEFINITION",
        "title": "Project Aim, Objectives & Boundaries",
        "subtitle": "Clear, measurable objectives with strict academic and domain scoping",
        "content": """
        <div style="display: grid; grid-template-columns: 3fr 2fr; gap: 20px;">
            <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 20px;">
                <h3 style="color: #1B365D; margin-top: 0;">Core Objectives</h3>
                <ol style="font-size: 13pt; line-height: 1.6; color: #333;">
                    <li><strong>Audit & Preprocess:</strong> Audit 11,162 customer records, handle unknowns, resolve data leakage.</li>
                    <li><strong>Exploratory Analysis:</strong> Uncover demographic U-curves, debt impact, and campaign timing patterns.</li>
                    <li><strong>Benchmark 4 Classifiers:</strong> Train Logistic Regression, Decision Tree, Random Forest, and XGBoost.</li>
                    <li><strong>Explain Predictions:</strong> Apply SHAP (global feature importance) and LIME (local customer reasoning).</li>
                    <li><strong>Deliver Actionable Strategy:</strong> Formulate a 3-tier customer targeting strategy & Power BI dashboard.</li>
                </ol>
            </div>
            <div style="background: #FDEDEC; border: 1.5px solid #F5C6CB; border-radius: 8px; padding: 20px;">
                <h3 style="color: #C0392B; margin-top: 0;">Scope Exclusions (What We Do NOT Do)</h3>
                <ul style="font-size: 12.5pt; line-height: 1.6; color: #333;">
                    <li><strong>NOT Credit Risk Underwriting:</strong> <code>default</code> is an input feature, not a loan default prediction project.</li>
                    <li><strong>NOT Customer Churn Prediction:</strong> Focus is exclusively on acquisition of deposit accounts.</li>
                    <li><strong>NOT AML / Fraud Detection:</strong> No transaction tracking.</li>
                    <li><strong>NO Black-Box Over-Complexity:</strong> Deep learning & quantum ML avoided in favor of explainable gradient boosting.</li>
                </ul>
            </div>
        </div>
        """
    },
    {
        "num": 5,
        "category": "DATASET & METADATA",
        "title": "Dataset: bank.csv Dimensions & Integrity",
        "subtitle": "11,162 real-world customer interactions from a Portuguese retail bank campaign",
        "content": """
        <div style="display: grid; grid-template-columns: 3fr 2fr; gap: 20px;">
            <div>
                <table style="width: 100%; border-collapse: collapse; font-size: 12pt;">
                    <tr style="background: #1B365D; color: white;">
                        <th style="padding: 8px; text-align: left;">Dataset Property</th>
                        <th style="padding: 8px; text-align: left;">Verified Value</th>
                    </tr>
                    <tr style="background: white;"><td style="padding: 7px; border-bottom: 1px solid #ddd;">Source Data File</td><td style="padding: 7px; border-bottom: 1px solid #ddd;"><code>bank.csv</code> (Portuguese Bank Direct Marketing)</td></tr>
                    <tr style="background: #F8FAFC;"><td style="padding: 7px; border-bottom: 1px solid #ddd;">Total Records</td><td style="padding: 7px; border-bottom: 1px solid #ddd;"><strong>11,162 customer interaction rows</strong></td></tr>
                    <tr style="background: white;"><td style="padding: 7px; border-bottom: 1px solid #ddd;">Total Attributes</td><td style="padding: 7px; border-bottom: 1px solid #ddd;">16 input features + 1 target variable</td></tr>
                    <tr style="background: #F8FAFC;"><td style="padding: 7px; border-bottom: 1px solid #ddd;">Target Variable</td><td style="padding: 7px; border-bottom: 1px solid #ddd;"><code>deposit</code> (Binary: 'yes' / 'no')</td></tr>
                    <tr style="background: white;"><td style="padding: 7px; border-bottom: 1px solid #ddd;">Class Distribution</td><td style="padding: 7px; border-bottom: 1px solid #ddd;">Yes: <strong>5,289 (47.38%)</strong> | No: <strong>5,873 (52.62%)</strong></td></tr>
                    <tr style="background: #F8FAFC;"><td style="padding: 7px; border-bottom: 1px solid #ddd;">Missing Values (NaN)</td><td style="padding: 7px; border-bottom: 1px solid #ddd;"><strong>0 actual null values</strong> (Complete data)</td></tr>
                    <tr style="background: white;"><td style="padding: 7px; border-bottom: 1px solid #ddd;">Duplicate Records</td><td style="padding: 7px; border-bottom: 1px solid #ddd;"><strong>0 duplicate rows</strong></td></tr>
                </table>
            </div>
            <div style="background: #EBF8FF; border: 1.5px solid #BEE3F8; border-radius: 8px; padding: 18px;">
                <h4 style="color: #2B6CB0; margin-top: 0; font-size: 14pt;">Key Examiner Decision: SMOTE Rationale</h4>
                <p style="font-size: 12pt; line-height: 1.5; color: #2D3748;">
                    <strong>Imbalance Ratio: 1.11 : 1</strong><br>
                    The target class is near 50/50 balance (47.4% vs 52.6%).<br><br>
                    <strong>Viva Answer:</strong> <em>"SMOTE was formally evaluated but deliberately not applied. SMOTE is designed for severe class skews (e.g. 5% vs 95%). Applying synthetic interpolation to an already balanced cohort would introduce synthetic noise without statistical justification."</em>
                </p>
            </div>
        </div>
        """
    },
    {
        "num": 6,
        "category": "DATA PREPARATION",
        "title": "Data Preprocessing & Data Leakage Elimination",
        "subtitle": "Leakage-safe feature engineering producing 34 model-ready attributes",
        "content": """
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
            <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 18px;">
                <h3 style="color: #1B365D; margin-top: 0; font-size: 14pt;">Feature Engineering & Hygiene</h3>
                <ul style="font-size: 12.5pt; line-height: 1.5; color: #333;">
                    <li><strong>Handling "unknown" strings:</strong> Kept as informative categories (e.g., <code>poutcome='unknown'</code> represents first-time customer contact).</li>
                    <li><strong><code>was_previously_contacted</code>:</strong> Engineered binary flag from <code>pdays != -1</code> to resolve non-linear sentinel coding.</li>
                    <li><strong>Age Cohort Bins:</strong> Discretized into Young, Middle-aged, Senior, and Elder for demographic reporting.</li>
                    <li><strong>Encoding:</strong> Binary mapping {0,1}, ordinal mapping (education, month), and one-hot encoding (job, marital, contact, poutcome) &rarr; <strong>34 features</strong>.</li>
                </ul>
            </div>
            <div style="background: #FDEDEC; border: 2px solid #E74C3C; border-radius: 8px; padding: 18px;">
                <h3 style="color: #C0392B; margin-top: 0; font-size: 14pt;">CRITICAL SAFEGUARD: Exclusion of 'duration'</h3>
                <ul style="font-size: 12.5pt; line-height: 1.5; color: #333;">
                    <li><strong>What is 'duration'?</strong> Elapsed call length in seconds.</li>
                    <li><strong>Why is it Data Leakage?</strong> Call duration is known <em>only after</em> a call ends. However, the bank must decide <em>who to call before dialing</em>.</li>
                    <li><strong>The Danger:</strong> Including duration artificially inflates model metrics to >90% accuracy, but the model becomes 100% useless in production.</li>
                    <li><strong>Action Taken:</strong> <code>duration</code> was strictly dropped from all model feature spaces and isolated exclusively to EDA.</li>
                </ul>
            </div>
        </div>
        """
    },
    {
        "num": 7,
        "category": "EXPLORATORY DATA ANALYSIS (EDA)",
        "title": "Customer Profiling: Demographic & Financial Findings",
        "subtitle": "Strong empirical signals across customer age cohorts, professions, and debt burdens",
        "content": """
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
            <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 18px;">
                <h3 style="color: #1B365D; margin-top: 0; font-size: 14pt;">1. The Age Receptivity U-Curve</h3>
                <p style="font-size: 12.5pt; color: #333;">
                    &bull; <strong>Elder (71+):</strong> <strong style="color: #27AE60;">80.6% subscription rate</strong><br>
                    &bull; <strong>Young (18–35):</strong> <strong style="color: #2980B9;">51.5% subscription rate</strong><br>
                    &bull; <strong>Middle-aged (36–55):</strong> <span style="color: #C0392B;">42.5% subscription rate</span><br>
                    <em>Middle-aged customers have peak household expenses, whereas young adults and retirees have surplus investment liquidity.</em>
                </p>
                <h3 style="color: #1B365D; margin-top: 14px; font-size: 14pt;">2. Profession Disparities</h3>
                <p style="font-size: 12.5pt; color: #333;">
                    &bull; <strong>Students:</strong> 74.7% | <strong>Retired:</strong> 66.3%<br>
                    &bull; <strong>Management:</strong> 50.7% | <strong>Technicians:</strong> 45.2%<br>
                    &bull; <strong>Blue-collar:</strong> only 36.4% | <strong>Services:</strong> 39.9%
                </p>
            </div>
            <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 18px;">
                <h3 style="color: #1B365D; margin-top: 0; font-size: 14pt;">3. Financial Liquidity (Account Balance)</h3>
                <p style="font-size: 12.5pt; color: #333;">
                    &bull; <strong>Subscribers average balance:</strong> €1,804<br>
                    &bull; <strong>Non-subscribers average balance:</strong> €1,280<br>
                    &bull; <strong>Liquidity Premium:</strong> Subscribers maintain <strong>+41% higher liquidity</strong>.<br>
                    &bull; Conversion increases monotonically from 38.6% (low) to 58.2% (affluent).
                </p>
                <h3 style="color: #1B365D; margin-top: 14px; font-size: 14pt;">4. Debt Burden Suppression</h3>
                <p style="font-size: 12.5pt; color: #333;">
                    &bull; <strong>Debt-Free Customers:</strong> <strong style="color: #27AE60;">57.2% conversion</strong><br>
                    &bull; <strong>Housing Loan Holders:</strong> 36.6% conversion<br>
                    &bull; <strong>Dual Loan Holders (Housing + Personal):</strong> <span style="color: #C0392B;">only 29.8%</span>
                </p>
            </div>
        </div>
        """
    },
    {
        "num": 8,
        "category": "EXPLORATORY DATA ANALYSIS (EDA)",
        "title": "Campaign Behavior: Timing & Saturation Dynamics",
        "subtitle": "Critical operational lessons on contact caps, calendar seasonality, and prior outcomes",
        "content": """
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
            <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 18px;">
                <h3 style="color: #1B365D; margin-top: 0; font-size: 14pt;">1. The 4-Contact Saturation Cap</h3>
                <p style="font-size: 12.5pt; color: #333;">
                    &bull; <strong>Contact 1:</strong> 54.8% conversion rate<br>
                    &bull; <strong>Contacts 2–3:</strong> 48.2% conversion rate<br>
                    &bull; <strong>Contacts 4–5:</strong> drops to 38.5%<br>
                    &bull; <strong>Contacts 6+:</strong> collapses to <strong>34.2%</strong><br>
                    <span style="color: #C0392B; font-weight: bold;">Takeaway: Calling someone >4 times yields negative ROI and customer annoyance.</span>
                </p>
                <h3 style="color: #1B365D; margin-top: 14px; font-size: 14pt;">2. Channel Effectiveness</h3>
                <p style="font-size: 12.5pt; color: #333;">
                    &bull; <strong>Cellular outreach:</strong> 54.3% conversion<br>
                    &bull; <strong>Unknown/unverified channel:</strong> only 22.6% conversion
                </p>
            </div>
            <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 18px;">
                <h3 style="color: #1B365D; margin-top: 0; font-size: 14pt;">3. The May Campaign Paradox</h3>
                <p style="font-size: 12.5pt; color: #333;">
                    &bull; <strong>May:</strong> Highest volume (2,824 calls = 25.3% of total), but produced <strong>lowest conversion (39.8%)</strong>.<br>
                    &bull; <strong>March (86.5%), September (84.3%), October (82.1%):</strong> Delivered exceptional response on smaller, focused volumes.<br>
                    <span style="color: #27AE60; font-weight: bold;">Takeaway: Reallocate call-center capacity from May to autumn months.</span>
                </p>
                <h3 style="color: #1B365D; margin-top: 14px; font-size: 14pt;">4. Power of Prior Success (poutcome)</h3>
                <p style="font-size: 12.5pt; color: #333;">
                    &bull; Customers who subscribed in a prior campaign converted at <strong style="color: #27AE60; font-size: 14pt;">91.3%</strong> in this campaign.
                </p>
            </div>
        </div>
        """
    },
    {
        "num": 9,
        "category": "METHODOLOGY & WORKFLOW PIPELINE",
        "title": "End-to-End Analytics & Modeling Architecture",
        "subtitle": "From raw banking ingestion to executive decision deployment",
        "content": """
        <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 20px; font-family: monospace; font-size: 13pt; line-height: 1.8; color: #1B365D; text-align: center;">
            <strong>[Raw Data Ingestion]</strong> bank.csv (11,162 customer records, 17 features)<br>
            &darr;<br>
            <strong>[Data Hygiene & Leakage Exclusion]</strong> Zero NaNs | duration dropped | was_previously_contacted engineered<br>
            &darr;<br>
            <strong>[Encoding & Transformation]</strong> Binary {0,1} | Ordinal | One-Hot Encoding &rarr; 34 Model Predictors<br>
            &darr;<br>
            <strong>[Stratified Partitioning]</strong> 80% Train (8,929 rows) | 20% Held-Out Test (2,233 rows)<br>
            &darr;<br>
            <strong>[Model Benchmarking]</strong> Logistic Regression &rarr; Decision Tree &rarr; Random Forest &rarr; <strong>XGBoost</strong><br>
            &darr;<br>
            <strong>[Model Selection]</strong> Champion Selected: XGBoost (F1 = 0.6974, ROC-AUC = 0.7898)<br>
            &darr;<br>
            <strong>[Explainability Layer]</strong> Global Attribution (SHAP) + Individual Customer Explanations (LIME)<br>
            &darr;<br>
            <strong>[Business Deployment]</strong> 3-Tier Priority Matrix + 4-Page Power BI Executive Dashboard
        </div>
        """
    },
    {
        "num": 10,
        "category": "MODEL PERFORMANCE & BENCHMARKING",
        "title": "Four-Model Empirical Benchmark Results",
        "subtitle": "Evaluated on identical hold-out test set (2,233 records, 34 pre-contact features)",
        "content": """
        <div>
            <table style="width: 100%; border-collapse: collapse; font-size: 12.5pt; margin-bottom: 20px;">
                <tr style="background: #1B365D; color: white;">
                    <th style="padding: 10px; text-align: left;">Model Architecture</th>
                    <th style="padding: 10px; text-align: center;">Accuracy</th>
                    <th style="padding: 10px; text-align: center;">Precision</th>
                    <th style="padding: 10px; text-align: center;">Recall</th>
                    <th style="padding: 10px; text-align: center;">F1-Score</th>
                    <th style="padding: 10px; text-align: center;">ROC-AUC</th>
                    <th style="padding: 10px; text-align: left;">Role in Project Storyline</th>
                </tr>
                <tr style="background: white;"><td style="padding: 9px; border-bottom: 1px solid #ddd;"><strong>Logistic Regression</strong></td><td style="padding: 9px; text-align: center; border-bottom: 1px solid #ddd;">0.6776</td><td style="padding: 9px; text-align: center; border-bottom: 1px solid #ddd;">0.6886</td><td style="padding: 9px; text-align: center; border-bottom: 1px solid #ddd;">0.5832</td><td style="padding: 9px; text-align: center; border-bottom: 1px solid #ddd;">0.6315</td><td style="padding: 9px; text-align: center; border-bottom: 1px solid #ddd;">0.7313</td><td style="padding: 9px; border-bottom: 1px solid #ddd;">Linear Baseline Classifier</td></tr>
                <tr style="background: #F8FAFC;"><td style="padding: 9px; border-bottom: 1px solid #ddd;"><strong>Decision Tree (depth=5)</strong></td><td style="padding: 9px; text-align: center; border-bottom: 1px solid #ddd;">0.6686</td><td style="padding: 9px; text-align: center; border-bottom: 1px solid #ddd;"><strong>0.8206</strong></td><td style="padding: 9px; text-align: center; border-bottom: 1px solid #ddd;">0.3847</td><td style="padding: 9px; text-align: center; border-bottom: 1px solid #ddd;">0.5238</td><td style="padding: 9px; text-align: center; border-bottom: 1px solid #ddd;">0.7323</td><td style="padding: 9px; border-bottom: 1px solid #ddd;">Interpretable Rules; Low Recall</td></tr>
                <tr style="background: white;"><td style="padding: 9px; border-bottom: 1px solid #ddd;"><strong>Random Forest (100 trees)</strong></td><td style="padding: 9px; text-align: center; border-bottom: 1px solid #ddd;">0.7147</td><td style="padding: 9px; text-align: center; border-bottom: 1px solid #ddd;">0.7539</td><td style="padding: 9px; text-align: center; border-bottom: 1px solid #ddd;">0.5907</td><td style="padding: 9px; text-align: center; border-bottom: 1px solid #ddd;">0.6624</td><td style="padding: 9px; text-align: center; border-bottom: 1px solid #ddd;">0.7770</td><td style="padding: 9px; border-bottom: 1px solid #ddd;">Ensemble Bagging Benchmark</td></tr>
                <tr style="background: #EAF7EE; border: 2px solid #27AE60;"><td style="padding: 9px; color: #1E8449;"><strong>XGBoost (Champion)</strong></td><td style="padding: 9px; text-align: center; font-weight: bold; color: #1E8449;">0.7385</td><td style="padding: 9px; text-align: center; color: #1E8449;">0.7718</td><td style="padding: 9px; text-align: center; font-weight: bold; color: #1E8449;">0.6361</td><td style="padding: 9px; text-align: center; font-weight: bold; color: #1E8449;">0.6974</td><td style="padding: 9px; text-align: center; font-weight: bold; color: #1E8449;">0.7898</td><td style="padding: 9px; font-weight: bold; color: #1E8449;">Sequential Gradient Boosting</td></tr>
            </table>
            <div style="background: #EBF8FF; border: 1.5px solid #BEE3F8; border-radius: 8px; padding: 14px; font-size: 12.5pt; color: #2C5282;">
                <strong>Why XGBoost Wins:</strong> Achieves both the highest <strong>F1-Score (0.6974)</strong> and highest <strong>ROC-AUC (0.7898)</strong>. Captures 673 true subscribers while generating only 199 false calls, providing the ideal commercial balance between revenue capture and cost avoidance.
            </div>
        </div>
        """
    },
    {
        "num": 11,
        "category": "THEORETICAL FOUNDATIONS",
        "title": "Understanding the Evaluation Metrics in Banking Context",
        "subtitle": "Why accuracy alone is inadequate and how each metric reflects real business costs",
        "content": """
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
            <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 18px;">
                <h4 style="color: #1B365D; margin: 0 0 6px 0; font-size: 14pt;">Precision = 77.18% (XGBoost)</h4>
                <p style="font-size: 12pt; color: #333; margin: 0 0 14px 0;">
                    <em>"Of all customers our model flags as Yes, 77.2% actually subscribe."</em><br>
                    <strong>Banking Impact:</strong> High precision prevents wasting call-center payroll and telephony fees on disinterested customers.
                </p>
                <h4 style="color: #1B365D; margin: 0 0 6px 0; font-size: 14pt;">Recall = 63.61% (XGBoost)</h4>
                <p style="font-size: 12pt; color: #333; margin: 0;">
                    <em>"Of all potential subscribers in the market, our model catches 63.6%."</em><br>
                    <strong>Banking Impact:</strong> High recall prevents the bank from leaving valuable deposit balances on the table.
                </p>
            </div>
            <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 18px;">
                <h4 style="color: #1B365D; margin: 0 0 6px 0; font-size: 14pt;">F1-Score = 0.6974 (Champion Metric)</h4>
                <p style="font-size: 12pt; color: #333; margin: 0 0 14px 0;">
                    <em>"Harmonic mean of Precision and Recall."</em><br>
                    <strong>Why it matters:</strong> Because wasting calls (False Positives) and missing revenue (False Negatives) are both costly, F1 balances both operational priorities.
                </p>
                <h4 style="color: #1B365D; margin: 0 0 6px 0; font-size: 14pt;">ROC-AUC = 0.7898</h4>
                <p style="font-size: 12pt; color: #333; margin: 0;">
                    <em>"Measures ranking discriminability across all thresholds."</em><br>
                    <strong>Interpretation:</strong> If you randomly select one subscriber and one non-subscriber, XGBoost ranks the subscriber higher ~79% of the time.
                </p>
            </div>
        </div>
        """
    },
    {
        "num": 12,
        "category": "TRANSPARENCY & XAI FRAMEWORK",
        "title": "Model Explainability: SHAP vs. LIME",
        "subtitle": "Opening the XGBoost black box for portfolio strategy and frontline agent empowerment",
        "content": """
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
            <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 18px;">
                <h3 style="color: #1B365D; margin-top: 0; font-size: 14pt;">SHAP: Global Portfolio View</h3>
                <p style="font-size: 11.5pt; color: #444;">Based on Shapley game-theoretic attribution across all 2,233 test observations:</p>
                <ol style="font-size: 11.5pt; line-height: 1.5; color: #333;">
                    <li><strong>Month of Contact (0.3409):</strong> Dominant seasonal cycle</li>
                    <li><strong>Prior Campaign Success (0.2698):</strong> Highest positive boost</li>
                    <li><strong>Unknown Channel (0.2364):</strong> Negative suppression</li>
                    <li><strong>Day of Month (0.2152):</strong> Payday liquidity rhythm</li>
                    <li><strong>Account Balance (0.2080):</strong> Liquid wealth driver</li>
                </ol>
                <p style="font-size: 11.5pt; color: #2B6CB0; margin: 0;"><strong>Viva Role:</strong> Answers what features the bank executive should prioritize strategically.</p>
            </div>
            <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 18px;">
                <h3 style="color: #1B365D; margin-top: 0; font-size: 14pt;">LIME: Local Frontline Case Studies</h3>
                <p style="font-size: 11.5pt; color: #444;">Explains individual customer predictions for call-center agents:</p>
                <div style="background: #EAF7EE; border-left: 3px solid #27AE60; padding: 8px; margin-bottom: 8px;">
                    <strong style="color: #27AE60;">Example A (Predicted YES):</strong><br>
                    No housing loan (+0.0866), cellular channel (+0.0802), early calendar month (+0.1513) &rarr; Model predicts 78.4% subscription likelihood.
                </div>
                <div style="background: #FDEDEC; border-left: 3px solid #E74C3C; padding: 8px;">
                    <strong style="color: #C0392B;">Example B (Predicted NO):</strong><br>
                    No prior campaign success (-0.2318), active mortgage, landline &rarr; Flagged as non-subscriber.
                </div>
            </div>
        </div>
        """
    },
    {
        "num": 13,
        "category": "STRATEGIC RECOMMENDATIONS",
        "title": "Actionable Marketing Strategy & 3-Tier Priority Matrix",
        "subtitle": "Seven concrete operational guidelines derived directly from empirical project findings",
        "content": """
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
            <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 18px;">
                <h3 style="color: #1B365D; margin-top: 0; font-size: 14pt;">Customer Targeting Priority Matrix</h3>
                <table style="width: 100%; border-collapse: collapse; font-size: 11pt;">
                    <tr style="background: #1B365D; color: white;">
                        <th style="padding: 6px;">Tier</th><th style="padding: 6px;">Segment</th><th style="padding: 6px;">Yield</th>
                    </tr>
                    <tr style="background: #EAF7EE;"><td style="padding: 6px;"><strong>Tier 1</strong></td><td style="padding: 6px;">Past Campaign Successes</td><td style="padding: 6px; font-weight: bold; color: #27AE60;">91.3%</td></tr>
                    <tr style="background: #EAF7EE;"><td style="padding: 6px;"><strong>Tier 1</strong></td><td style="padding: 6px;">Retirees & Seniors (65+)</td><td style="padding: 6px; font-weight: bold; color: #27AE60;">66.3%</td></tr>
                    <tr style="background: #EAF7EE;"><td style="padding: 6px;"><strong>Tier 1</strong></td><td style="padding: 6px;">Affluent Debt-Free Clients</td><td style="padding: 6px; font-weight: bold; color: #27AE60;">62.8%</td></tr>
                    <tr style="background: white;"><td style="padding: 6px;"><strong>Tier 2</strong></td><td style="padding: 6px;">Young Unencumbered Savers</td><td style="padding: 6px; color: #2980B9;">57.2%</td></tr>
                    <tr style="background: #FDEDEC;"><td style="padding: 6px;"><strong>Tier 3</strong></td><td style="padding: 6px;">Debt-Burdened Mid-Age Workers</td><td style="padding: 6px; color: #C0392B;">29.8%</td></tr>
                </table>
            </div>
            <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 18px;">
                <h3 style="color: #1B365D; margin-top: 0; font-size: 14pt;">Seven Campaign Action Rules</h3>
                <ol style="font-size: 11pt; line-height: 1.45; color: #333; margin: 0; padding-left: 18px;">
                    <li><strong>Re-target Past Converters First:</strong> Initiate with poutcome=success leads.</li>
                    <li><strong>Enforce 4-Contact Cap:</strong> Terminate calling after 4 attempts.</li>
                    <li><strong>Shift Budget from May to Autumn:</strong> Reallocate to Mar, Sep, Oct.</li>
                    <li><strong>Loan-Based List Cleansing:</strong> Suppress dual-loan holders.</li>
                    <li><strong>Wealth-Preservation Products:</strong> Tailored fixed terms for seniors.</li>
                    <li><strong>Cellular Channel Mandate:</strong> Deprecate unverified landlines.</li>
                    <li><strong>Pre-Call Model Scoring:</strong> Score lists with XGBoost; call top deciles.</li>
                </ol>
            </div>
        </div>
        """
    },
    {
        "num": 14,
        "category": "BUSINESS INTELLIGENCE & VISUALIZATION",
        "title": "Power BI Executive Dashboard Architecture",
        "subtitle": "Four dedicated report views connecting business stakeholders to data intelligence",
        "content": """
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
            <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 18px;">
                <h4 style="color: #1B365D; margin: 0 0 6px 0; font-size: 13.5pt;">Page 1: Customer Overview</h4>
                <p style="font-size: 11pt; color: #444; margin: 0 0 12px 0;">Baseline metrics: Total customers (11,162), subscribers (5,289), 47.4% baseline, job distribution bar chart, age cohort breakdown, debt obligation split.</p>
                <h4 style="color: #1B365D; margin: 0 0 6px 0; font-size: 13.5pt;">Page 2: Customer Subscription Analysis</h4>
                <p style="font-size: 11pt; color: #444; margin: 0;">Interactive slicers: Subscription rate across professions (students 74.7%, retirees 66.3%), age U-curve, monotonic balance tier yield, 2x2 loan burden matrix.</p>
            </div>
            <div style="background: #F8FAFC; border: 1px solid #D9E2EC; border-radius: 8px; padding: 18px;">
                <h4 style="color: #1B365D; margin: 0 0 6px 0; font-size: 13.5pt;">Page 3: Campaign Analysis</h4>
                <p style="font-size: 11pt; color: #444; margin: 0 0 12px 0;">Operational metrics: Dual-axis monthly volume vs. conversion, contact frequency diminishing returns curve (4-call cap), prior outcome yield, channel effectiveness.</p>
                <h4 style="color: #1B365D; margin: 0 0 6px 0; font-size: 13.5pt;">Page 4: Model Results & Explainability</h4>
                <p style="font-size: 11pt; color: #444; margin: 0;">ML benchmark scorecard (LR vs DT vs RF vs XGBoost), horizontal SHAP feature importance tornado chart, interactive segment targeting card grid.</p>
            </div>
        </div>
        """
    },
    {
        "num": 15,
        "category": "CRITICAL EVALUATION & ROADMAP",
        "title": "Project Limitations & Future Scope",
        "subtitle": "Honest academic evaluation of analytical boundaries and enterprise deployment roadmap",
        "content": """
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
            <div style="background: #FDEDEC; border: 1px solid #F5C6CB; border-radius: 8px; padding: 18px;">
                <h3 style="color: #C0392B; margin-top: 0; font-size: 14pt;">Honest Project Limitations</h3>
                <ul style="font-size: 12pt; line-height: 1.5; color: #333;">
                    <li><strong>Geographic Specificity:</strong> Single Portuguese bank; interest rate regimes and savings behavior may vary in other international markets.</li>
                    <li><strong>Absence of Monetary Amounts:</strong> Binary outcome recorded without exact deposit values; precise euro ROI cannot be calculated.</li>
                    <li><strong>Single Product Scope:</strong> Covers term deposits only; cross-selling mutual funds or credit cards unobserved.</li>
                    <li><strong>Likelihood vs. Certainty:</strong> Model predicts probability; does not guarantee subscription.</li>
                </ul>
            </div>
            <div style="background: #EAF7EE; border: 1px solid #C3E6CB; border-radius: 8px; padding: 18px;">
                <h3 style="color: #27AE60; margin-top: 0; font-size: 14pt;">Future Technical Scope</h3>
                <ul style="font-size: 12pt; line-height: 1.5; color: #333;">
                    <li><strong>Real-Time API Deployment:</strong> Serve XGBoost scoring endpoints via FastAPI into bank CRM systems (Salesforce / HubSpot).</li>
                    <li><strong>Uplift Modeling:</strong> Identify true persuation prospects (customers who subscribe <em>only</em> if called).</li>
                    <li><strong>A/B Live Testing:</strong> Run champion-challenger campaign splits against random control groups.</li>
                    <li><strong>Multi-Product Extension:</strong> Expand to wealth management products.</li>
                </ul>
            </div>
        </div>
        """
    },
    {
        "num": 16,
        "category": "PROJECT SUMMARY & CLOSING",
        "title": "Conclusion & Final Takeaways",
        "subtitle": "Data-driven customer intelligence replaces random calling with targeted precision",
        "content": """
        <div style="background: #F8FAFC; border: 1.5px solid #D9E2EC; border-radius: 10px; padding: 25px; text-align: left; max-width: 900px; margin: 0 auto;">
            <h3 style="color: #1B365D; margin-top: 0;">Summary of Completed Work</h3>
            <ul style="font-size: 13pt; line-height: 1.6; color: #333;">
                <li><strong>Dataset Audited:</strong> 11,162 records, balanced 47.4% / 52.6% (SMOTE deliberately omitted).</li>
                <li><strong>Leakage Safeguard:</strong> <code>duration</code> excluded from predictive modeling; 34 pre-contact features engineered.</li>
                <li><strong>Champion Model Established:</strong> XGBoost achieved superior <strong>F1 (0.6974)</strong> and <strong>ROC-AUC (0.7898)</strong>.</li>
                <li><strong>Explainability Delivered:</strong> SHAP portfolio rankings and LIME frontline case explanations.</li>
                <li><strong>Business Deployment Ready:</strong> 3-tier targeting matrix, 7 campaign rules, and 4-page Power BI dashboard.</li>
            </ul>
            <div style="text-align: center; margin-top: 25px;">
                <span style="display: inline-block; background: #1B365D; color: white; padding: 10px 30px; border-radius: 20px; font-size: 14pt; font-weight: bold;">
                    Thank You | Questions & Discussion
                </span>
            </div>
        </div>
        """
    }
]

def generate_interactive_html():
    slides_html = ""
    for s in SLIDES:
        slides_html += f"""
        <div class="slide" id="slide-{s['num']}">
            <div class="slide-header">
                <div class="slide-badge">{s['category']}</div>
                <h1 class="slide-title">{s['title']}</h1>
                <div class="slide-subtitle">{s['subtitle']}</div>
            </div>
            <div class="slide-content">
                {s['content']}
            </div>
            <div class="slide-footer">
                <span>MIT-WPU B.Sc. Computer Science (Honours) — Final Year Project | Student: Anuja</span>
                <span>Slide {s['num']} of {len(SLIDES)}</span>
            </div>
        </div>
        """
        
    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Final Project Presentation — Customer Intelligence & Risk Profiling</title>
<style>
    @page {{
        size: 16in 9in landscape;
        margin: 0;
    }}
    * {{
        box-sizing: border-box;
    }}
    body {{
        margin: 0;
        padding: 0;
        background-color: #0F172A;
        font-family: 'Calibri', 'Segoe UI', Arial, sans-serif;
        color: #333333;
        display: flex;
        flex-direction: column;
        align-items: center;
    }}
    .nav-bar {{
        position: fixed;
        bottom: 20px;
        background: rgba(27, 54, 93, 0.9);
        padding: 10px 25px;
        border-radius: 30px;
        display: flex;
        gap: 15px;
        align-items: center;
        color: white;
        z-index: 1000;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
    }}
    .nav-btn {{
        background: #3498DB;
        color: white;
        border: none;
        padding: 8px 18px;
        border-radius: 20px;
        cursor: pointer;
        font-weight: bold;
        font-size: 11pt;
    }}
    .nav-btn:hover {{
        background: #2980B9;
    }}
    .slide {{
        width: 1333px;
        height: 750px;
        background: white;
        margin: 25px 0;
        padding: 35px 50px 25px 50px;
        position: relative;
        display: flex;
        flex-direction: column;
        box-shadow: 0 8px 25px rgba(0,0,0,0.4);
        page-break-after: always;
        overflow: hidden;
    }}
    .slide-header {{
        border-bottom: 2px solid #1B365D;
        padding-bottom: 8px;
        margin-bottom: 20px;
    }}
    .slide-badge {{
        font-size: 10pt;
        font-weight: bold;
        color: #3498DB;
        text-transform: uppercase;
        letter-spacing: 1px;
    }}
    .slide-title {{
        margin: 4px 0 2px 0;
        color: #1B365D;
        font-size: 24pt;
        font-weight: bold;
    }}
    .slide-subtitle {{
        color: #7F8C8D;
        font-size: 13pt;
        font-style: italic;
    }}
    .slide-content {{
        flex-grow: 1;
    }}
    .slide-footer {{
        display: flex;
        justify-content: space-between;
        font-size: 10pt;
        color: #7F8C8D;
        border-top: 1px solid #E2E8F0;
        padding-top: 8px;
        margin-top: auto;
    }}
    @media print {{
        body {{
            background: white;
        }}
        .nav-bar {{
            display: none;
        }}
        .slide {{
            margin: 0;
            box-shadow: none;
            width: 100vw;
            height: 100vh;
        }}
    }}
</style>
</head>
<body>

<div class="nav-bar">
    <button class="nav-btn" onclick="prevSlide()">&#9664; Prev</button>
    <span id="slideIndicator" style="font-weight: bold; font-size: 12pt;">Slide 1 / {len(SLIDES)}</span>
    <button class="nav-btn" onclick="nextSlide()">Next &#9654;</button>
    <button class="nav-btn" onclick="window.print()" style="background: #2ECC71;">Print / Save PDF</button>
</div>

{slides_html}

<script>
    let currentSlide = 0;
    const slides = document.querySelectorAll('.slide');
    
    function updateSlide(idx) {{
        if (idx >= 0 && idx < slides.length) {{
            currentSlide = idx;
            slides[currentSlide].scrollIntoView({{ behavior: 'smooth' }});
            document.getElementById('slideIndicator').innerText = `Slide ${{currentSlide + 1}} / ${{slides.length}}`;
        }}
    }}
    
    function nextSlide() {{
        updateSlide(currentSlide + 1);
    }}
    
    function prevSlide() {{
        updateSlide(currentSlide - 1);
    }}
    
    document.addEventListener('keydown', (e) => {{
        if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') {{
            nextSlide();
        }} else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {{
            prevSlide();
        }}
    }});
</script>

</body>
</html>
"""
    with open("Final_Project_Presentation_Slides.html", "w", encoding="utf-8") as f:
        f.write(full_html)
    print("SUCCESS: Generated Final_Project_Presentation_Slides.html")
    
    # Also compile to PDF via Edge
    edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    curr_dir = os.getcwd()
    html_full_path = os.path.join(curr_dir, "Final_Project_Presentation_Slides.html")
    pdf_full_path = os.path.join(curr_dir, "Final_Project_Presentation.pdf")
    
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
        print(f"SUCCESS: Generated Final_Project_Presentation.pdf ({size_kb:.1f} KB)")
        
        # Copy to desktop as well
        desktop_pdf = r"C:\Users\anuja\OneDrive\Desktop\Final_Project_Presentation.pdf"
        import shutil
        shutil.copy2(pdf_full_path, desktop_pdf)
        print(f"Copied to Desktop: {desktop_pdf}")
    else:
        print("PDF compilation note:", res.stdout, res.stderr)

generate_interactive_html()
