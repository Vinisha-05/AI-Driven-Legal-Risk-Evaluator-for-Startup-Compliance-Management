# modules/recommender.py

import json
import os

# ------------------------------
# Load recommendation rules
# ------------------------------

def load_rules():
    """
    Load the JSON-based recommendation rules.
    """
    rules_path = os.path.join(os.path.dirname(__file__), "rules.json")
    if os.path.exists(rules_path):
        with open(rules_path, "r") as file:
            data = json.load(file)
        return data
    else:
        return {}


# ------------------------------
# Generate Recommendations
# ------------------------------

def get_recommendations(risks):
    """
    Get recommendations based on identified risks.
    Each risk keyword is matched with a recommendation from rules.json.
    Normalizes risk names (e.g., "Data Privacy Risk" -> "data privacy").
    """
    rules = load_rules()
    recommendations = {}

    for risk in risks:
        # Normalize key for matching: convert to lowercase and strip "risk" suffix
        # Example: "Data Privacy Risk" -> "data privacy"
        key = risk.lower().strip()
        # Remove "risk" suffix if present
        if key.endswith(" risk"):
            key = key[:-5].strip()  # Remove " risk" suffix
        
        # Try exact match first
        if key in rules:
            recommendations[risk] = rules[key]["recommendation"]
        else:
            # Try to find partial match (e.g., "healthcare compliance" -> "healthcare")
            matched = False
            for rule_key in rules.keys():
                if rule_key in key or key in rule_key:
                    recommendations[risk] = rules[rule_key]["recommendation"]
                    matched = True
                    break
            
            # Fallback recommendation if no match found
            if not matched:
                recommendations[risk] = (
                    "Review this area with a legal advisor to ensure compliance."
                )

    return recommendations
