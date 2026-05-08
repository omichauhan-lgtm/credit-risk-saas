# 🛡️ Credit Risk Intelligence SaaS

![Status](https://img.shields.io/badge/Status-Production_Ready-success?style=for-the-badge)
![Tech Stack](https://img.shields.io/badge/Stack-Python_|_Scikit--Learn_|_Streamlit_|_Docker-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

> **Enterprise-Grade Automated Credit Risk Assessment Platform**  
> *End-to-end Machine Learning pipeline for probability of default prediction and portfolio risk management.*

## 📌 Executive Summary
Credit Risk Intelligence is a robust SaaS application designed to assess borrower default risk using machine learning. Built to enterprise standards, the platform processes financial indicators (credit lines, debt, income, FICO score) through an optimized Logistic Regression pipeline with probability calibration, delivering accurate, real-time risk assessments and executive-level visualizations.

## 🏗 System Architecture

```mermaid
graph TD
    A[Client UI - Streamlit] -->|Input Profile| B(FastAPI/Backend Router)
    B --> C{Feature Engineering Pipeline}
    C -->|Scaled Features| D[Calibrated ML Model]
    D -->|Probability of Default| E[Risk Decision Engine]
    E --> F[Expected Loss Calculator]
    F --> A
    
    subgraph Data Pipeline
        G[(Raw Loan Data)] --> H[Data Imputation & Cleaning]
        H --> I[Feature Scaling]
        I --> J[Model Training & Cross-Validation]
        J --> D
    end
```

## 🚀 Key Features
* **Individual Risk Assessment**: Real-time scoring of single borrowers with interactive risk gauges.
* **Batch Portfolio Analysis**: Bulk process thousands of loan applications via CSV upload.
* **Scenario Comparison**: Stress test borrower profiles against Conservative, Base, and Optimistic economic scenarios.
* **Calibrated Probabilities**: Uses Scikit-Learn `CalibratedClassifierCV` to ensure PD (Probability of Default) outputs represent true statistical probabilities, not just decision boundaries.
* **Expected Loss (EL) Calculation**: Automatically computes EL = PD × LGD × EAD based on custom recovery rate assumptions.

## 🛠 Tech Stack
* **Machine Learning**: `scikit-learn`, `pandas`, `numpy`, `joblib`
* **Application Framework**: `Streamlit`
* **Data Visualization**: `Plotly` (Interactive Gauges & Bar Charts)
* **Infrastructure**: `Docker`, `Python 3.11+`

## 💻 Quick Start & Deployment

### Local Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/omichauhan-lgtm/credit-risk-saas.git
   cd credit-risk-saas
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Train the model (Required for first run):
   ```bash
   python models/train.py
   ```
4. Launch the application:
   ```bash
   streamlit run app.py
   ```

### Docker Deployment
```bash
docker build -t credit-risk-saas .
docker run -p 8501:8501 credit-risk-saas
```

---
*Built by [Omii Chauhan](https://github.com/omichauhan-lgtm)*
