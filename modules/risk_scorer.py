# modules/risk_scorer.py

def _normalize_value(v):
    """
    Normalize a numeric risk value to 0..1 scale.
    Accepts values like 0.65 (already 0..1) or 65 (0..100).
    Non-numeric returns 0.
    """
    try:
        x = float(v)
    except Exception:
        return 0.0

    # If value looks like percent (>=1) and <= 100, convert to 0..1
    if x > 1:
        # if user accidentally passed >100 (unlikely) clamp then divide
        if x > 100:
            x = min(x, 100)
        return x / 100.0
    # already 0..1
    return max(0.0, min(1.0, x))


def calculate_risk_score(risks: dict) -> float:
    """
    Input: risks -> dict mapping risk_name -> numeric risk (0..1 or 0..100).
    Output: final_score -> float in 0..100 (rounded to 2 decimals).
    """
    if not risks:
        return 0.0

    normalized = [_normalize_value(v) for v in risks.values()]
    avg = sum(normalized) / len(normalized)
    final_percent = round(avg * 100, 2)
    return final_percent


def explain_risk(text: str) -> str:
    """
    Simple placeholder for explainability text.
    Replace with your LIME/SHAP explanation function as needed.
    """
    # keep short if already present
    return "Top features influencing the score (placeholder explanation)."
