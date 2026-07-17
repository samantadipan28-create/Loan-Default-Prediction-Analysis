# Loan Default Prediction

A machine learning project to predict loan default risk using Kaggle's loan dataset. This end-to-end analysis covers data exploration, feature engineering, model building, and evaluation.

## Project Overview

**Objective**: Build a predictive model to classify loans as likely to default or not, enabling better risk assessment for lending decisions.

**Dataset**: Kaggle Loan Default Dataset
- **Rows**: 148,670 loan records
- **Target Variable**: `Status` (Default/Non-Default)
- **Features**: Borrower characteristics, loan details, payment history

**Skills Demonstrated**:
- Exploratory Data Analysis (EDA)
- Data Cleaning & Preprocessing
- Feature Engineering
- Machine Learning Model Building
- Model Evaluation & Interpretation

## Project Structure

```
loan-default-prediction/
├── data/
│   ├── raw/                    # Original Kaggle dataset
│   └── processed/              # Cleaned & engineered features
├── notebooks/
│   ├── 01_eda.ipynb           # Exploratory data analysis
│   ├── 02_data_cleaning.ipynb # Data cleaning & preparation
│   └── 03_modeling.ipynb      # Feature engineering & model building
├── models/                     # Saved trained models
├── outputs/
│   ├── plots/                 # Visualizations & charts
│   └── results/               # Model performance metrics
└── README.md
```

## Methodology

### 1. Exploratory Data Analysis (EDA)
- Distribution analysis of numerical and categorical features
- Identification of missing values and outliers
- Correlation analysis with target variable
- Class imbalance assessment

### 2. Data Cleaning
- Handling missing values (imputation strategies)
- Outlier detection and treatment
- Data type conversions
- Removal of duplicate records

### 3. Feature Engineering
- **Categorical Encoding**: One-hot encoding for categorical variables
- **Scaling**: Normalization/standardization of numerical features
- **Feature Selection**: Identifying high-impact features
- **New Features**: Creating derived features from existing ones

### 4. Model Building
Models tested:
- Logistic Regression (baseline)
- Random Forest
- Gradient Boosting (XGBoost/LightGBM)
- Support Vector Machine (SVM)

### 5. Evaluation
- **Metrics**: Accuracy, Precision, Recall, F1-Score, ROC-AUC
- **Cross-Validation**: K-fold validation for robust performance estimates
- **Class Imbalance Handling**: SMOTE or class weights to address imbalance

## Key Findings

*Update with actual results after model training*

- **Best Model**: [Model name with accuracy/AUC]
- **Most Important Features**: [Top 5 features driving predictions]
- **Model Performance**: [Precision/Recall trade-off analysis]
- **Business Insight**: [Actionable conclusion for lending decisions]

## Installation & Setup

### Prerequisites
- Python 3.8+
- Jupyter Notebook or JupyterLab

### Required Libraries
```bash
pip install pandas numpy scikit-learn matplotlib seaborn xgboost lightgbm
```

### Running the Project
1. Clone the repository
2. Navigate to the project directory
3. Open Jupyter and run notebooks in order:
   ```bash
   jupyter notebook notebooks/01_eda.ipynb
   ```
4. Follow through data cleaning, feature engineering, and modeling notebooks

## Results

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|-------|----------|-----------|--------|----------|---------|
| Logistic Regression | — | — | — | — | — |
| Random Forest | — | — | — | — | — |
| XGBoost | — | — | — | — | — |

*Insert actual results after model training*

## Feature Importance

Top features impacting default prediction:
1. [Feature 1] - [Importance %]
2. [Feature 2] - [Importance %]
3. [Feature 3] - [Importance %]
4. [Feature 4] - [Importance %]
5. [Feature 5] - [Importance %]

## Visualizations

- **Distribution Plots**: Feature distributions by default status
- **Correlation Heatmap**: Feature correlations with target
- **ROC Curve**: Model discrimination ability
- **Feature Importance Chart**: Top predictive features
- **Confusion Matrix**: Classification performance breakdown

## Next Steps & Improvements

- [ ] Hyperparameter tuning for optimal model performance
- [ ] Ensemble methods combining multiple models
- [ ] Deep learning approaches for complex patterns
- [ ] Model interpretability (SHAP values)
- [ ] Production deployment with API
- [ ] Real-time scoring pipeline

## Business Application

This model can be deployed to:
- **Automate** loan approval/rejection decisions
- **Reduce** default risk exposure
- **Improve** lending decisions with data-driven scoring
- **Monitor** portfolio health over time

## Author

**Dipan Samanta**
- BCA (Graduating 2026) | KPB Hinduja College, YCMOU
- Data Analyst | Building analytical portfolio
- GitHub: [@samantadipan28-create](https://github.com/samantadipan28-create)

## Acknowledgments

- Dataset: [Kaggle Loan Default Dataset]
- Inspiration: Real-world credit risk modeling challenges

## License

This project is open source and available for educational purposes.

---

**Last Updated**: [Current Date]  
**Status**: In Progress (Feature Engineering Stage)
