import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib
import os

def generate_synthetic_data(n_samples=50000):
    """
    Generates realistic credit data with logical correlations.
    """
    np.random.seed(42)
    
    data = {
        'income': np.random.lognormal(mean=10.8, sigma=0.6, size=n_samples), # Median ~50k
        'years_employed': np.random.randint(0, 40, size=n_samples),
        'fico_score': np.random.normal(700, 100, size=n_samples),
        'credit_lines_outstanding': np.random.randint(0, 15, size=n_samples)
    }
    
    df = pd.DataFrame(data)
    
    # Clip values to realistic ranges
    df['fico_score'] = df['fico_score'].clip(300, 850)
    df['income'] = df['income'].clip(10000, 1000000)
    
    # Derived features with correlations
    # Higher income -> Higher loan capability, but random
    df['loan_amt_outstanding'] = df['income'] * np.random.uniform(0.5, 5.0, size=n_samples)
    
    # Total debt is loan + other debts
    df['total_debt_outstanding'] = df['loan_amt_outstanding'] + (df['income'] * np.random.uniform(0, 2.0, size=n_samples))
    
    # --- TARGET VARIABLE GENERATION (LOGIC) ---
    # We define "Default" based on risk factors to train the model to find these patterns
    
    # 1. Debt-to-Income Ratio
    df['dti'] = df['total_debt_outstanding'] / df['income']
    
    # 2. Utilization
    df['utilization'] = df['loan_amt_outstanding'] / (df['total_debt_outstanding'] + 1)
    
    # Probability of Default (Base)
    df['pd_prob'] = 0.05 # Base 5% risk
    
    # Risk Factors
    df.loc[df['dti'] > 5, 'pd_prob'] += 0.3
    df.loc[df['dti'] > 8, 'pd_prob'] += 0.3
    df.loc[df['fico_score'] < 600, 'pd_prob'] += 0.25
    df.loc[df['fico_score'] < 500, 'pd_prob'] += 0.3
    df.loc[df['years_employed'] < 2, 'pd_prob'] += 0.1
    df.loc[df['credit_lines_outstanding'] > 10, 'pd_prob'] += 0.1
    
    # Mitigating Factors
    df.loc[df['fico_score'] > 750, 'pd_prob'] -= 0.15
    df.loc[df['years_employed'] > 10, 'pd_prob'] -= 0.1
    df.loc[df['income'] > 150000, 'pd_prob'] -= 0.1
    
    # Add noise
    df['pd_prob'] += np.random.normal(0, 0.05, size=n_samples)
    df['pd_prob'] = df['pd_prob'].clip(0, 1)
    
    # Generate binary target (1 = Default, 0 = Pay)
    df['default'] = np.random.binomial(1, df['pd_prob'])
    
    return df

def train_model():
    print("Generating synthetic data...")
    df = generate_synthetic_data()
    
    features = ['credit_lines_outstanding', 'loan_amt_outstanding', 'total_debt_outstanding', 'income', 'years_employed', 'fico_score']
    X = df[features]
    y = df['default']
    
    print("Training Random Forest Classifier...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
    model.fit(X_train, y_train)
    
    print("Model Evaluation:")
    print(classification_report(y_test, model.predict(X_test)))
    
    # Save model
    if not os.path.exists('models'):
        os.makedirs('models')
        
    # We save a dictionary of models (one per country)
    # For this demo, we use the same robust model for all, but scaled slightly differently in a real app
    # To keep it simple and robust, we'll save this one model and load it for all countries
    
    print("Saving model...")
    joblib.dump(model, 'models/real_model.joblib')
    print("Done! Model saved to models/real_model.joblib")

if __name__ == "__main__":
    train_model()
