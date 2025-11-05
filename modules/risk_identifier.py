import re

def identify_risks(clean_text):
    text = clean_text.lower()

    risks = {}

    # Data Privacy Risks
    privacy_keywords = ["personal data", "user data", "financial data", "cloud storage", "data collection", "data sharing"]
    if any(word in text for word in privacy_keywords):
        risks["Data Privacy Risk"] = 0.75

    # Financial Compliance Risks
    finance_keywords = ["bank", "credit card", "loan", "investment", "trading", "fintech", "insurance"]
    if any(word in text for word in finance_keywords):
        risks["Financial Compliance Risk"] = 0.65

    # AI Ethics Risks
    ai_keywords = ["ai", "artificial intelligence", "machine learning", "algorithm", "automation", "deep learning"]
    if any(word in text for word in ai_keywords):
        risks["AI Ethics Risk"] = 0.55

    # Healthcare or Sensitive Data Risks
    healthcare_keywords = ["medical", "health", "diagnosis", "patient", "hospital", "genetic"]
    if any(word in text for word in healthcare_keywords):
        risks["Healthcare Compliance Risk"] = 0.7

    # Consumer Protection Risks
    consumer_keywords = ["recommendation", "advertisement", "promotion", "customer", "review", "rating"]
    if any(word in text for word in consumer_keywords):
        risks["Consumer Protection Risk"] = 0.6

    # If no risks matched
    if not risks:
        risks["No_Significant_Risks"] = 1.0

    return risks
