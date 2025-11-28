import numpy as np
import pandas as pd

class MockModel:
    """
    A mock model that simulates credit risk prediction logic.
    This is used when the actual trained models are not available.
    """
    def __init__(self):
        pass

    def predict_proba(self, X):
        """
        Simulate prediction probability based on simple heuristics.
        Returns an array of shape (n_samples, 2) where column 1 is PD.
        """
        # Ensure X is a DataFrame
        if not isinstance(X, pd.DataFrame):
            X = pd.DataFrame(X)
            
        pd_scores = []
        
        for _, row in X.iterrows():
            # Base score
            score = 0.05
            
            # Factor 1: Debt to Income Ratio (proxy)
            if row['income'] > 0:
                dti = row['total_debt_outstanding'] / row['income']
                if dti > 5: score += 0.2
                elif dti > 3: score += 0.1
            
            # Factor 2: Credit Score (inverse relationship)
            # Assuming 300-850 range roughly
            if row['fico_score'] < 600: score += 0.3
            elif row['fico_score'] < 700: score += 0.1
            elif row['fico_score'] > 800: score -= 0.02
            
            # Factor 3: Utilization
            if row['loan_amt_outstanding'] > 0:
                util = row['loan_amt_outstanding'] / 500000 # Arbitrary max
                score += util * 0.1
                
            # Factor 4: Employment
            if row['years_employed'] < 2: score += 0.05
            if row['years_employed'] > 10: score -= 0.02
            
            # Clamp between 0.01 and 0.99
            score = max(0.01, min(0.99, score))
            
            # Add some random noise for realism
            score += np.random.normal(0, 0.01)
            score = max(0.01, min(0.99, score))
            
            pd_scores.append(score)
            
        # Return format similar to sklearn predict_proba: [prob_0, prob_1]
        probs = np.array(pd_scores)
        return np.column_stack((1 - probs, probs))

def load_mock_models():
    """Returns a dictionary of mock models for all countries"""
    countries = ['USA', 'UK', 'India', 'Canada', 'United Arab Emirates']
    return {country: MockModel() for country in countries}
