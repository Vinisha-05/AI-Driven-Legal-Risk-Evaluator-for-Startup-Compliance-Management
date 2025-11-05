from experta import KnowledgeEngine, Rule, Fact

# -------------------------------------------------------
# FACT CLASS: Represents a detected risk
# -------------------------------------------------------
class RiskFact(Fact):
    """Fact representing each risk type"""
    pass


# -------------------------------------------------------
# RULE ENGINE: Maps risks to compliance frameworks
# -------------------------------------------------------
class ComplianceEngine(KnowledgeEngine):
    def __init__(self):
        super().__init__()
        self.results = []

    # --- Data Privacy & Protection ---
    @Rule(RiskFact(risk="Data Privacy Risk"))
    def gdpr_rule(self):
        self.results.append("GDPR (EU) — General Data Protection Regulation: Requires consent, user rights, and secure data handling.")
        self.results.append("CCPA (US) — California Consumer Privacy Act: Gives users control over personal data sharing.")
        self.results.append("ISO 27001 — Global data security standard for information management.")

    # --- Financial & Banking Regulations ---
    @Rule(RiskFact(risk="Financial Compliance Risk"))
    def finance_rule(self):
        self.results.append("RBI (India) — Banking and Digital Payment Security Guidelines.")
        self.results.append("PCI-DSS — Payment Card Industry Data Security Standard: Protects credit/debit card data.")
        self.results.append("AML/KYC — Anti-Money Laundering and Know Your Customer compliance.")

    # --- Healthcare & Medical Data ---
    @Rule(RiskFact(risk="Healthcare Compliance Risk"))
    def healthcare_rule(self):
        self.results.append("HIPAA (US) — Protects patient data and medical privacy.")
        self.results.append("GDPR Health Data Clause — Regulates storage and processing of health information.")
        self.results.append("ISO 27799 — Health informatics and data protection standard.")

    # --- AI Ethics, Bias, and Transparency ---
    @Rule(RiskFact(risk="AI Ethics Risk"))
    def ai_ethics_rule(self):
        self.results.append("EU AI Act — Ensures transparency and accountability in AI systems.")
        self.results.append("OECD AI Principles — Promotes fairness, explainability, and user trust.")
        self.results.append("NIST AI Risk Management Framework — Encourages responsible AI system design.")

    # --- Consumer Rights and Advertising ---
    @Rule(RiskFact(risk="Consumer Protection Risk"))
    def consumer_rule(self):
        self.results.append("Consumer Protection Act (India) — Prevents misleading ads and unfair business practices.")
        self.results.append("FTC (US) Truth in Advertising Rules — Requires fairness and transparency in consumer promotions.")
        self.results.append("E-Commerce Guidelines — Protect digital consumers and require transparent refund policies.")

    # --- Intellectual Property Risks ---
    @Rule(RiskFact(risk="Intellectual Property Risk"))
    def ip_rule(self):
        self.results.append("WIPO (Global) — Protects patents, trademarks, and digital IP rights.")
        self.results.append("Copyright Act — Prevents unauthorized use or reproduction of creative content.")

    # --- Default: No major risks detected ---
    @Rule(RiskFact(risk="No_Significant_Risks"))
    def no_compliance(self):
        self.results.append("No specific compliance obligations identified.")


# -------------------------------------------------------
# MAIN FUNCTION: Triggers rule engine and returns results
# -------------------------------------------------------
def check_compliance(risks):
    engine = ComplianceEngine()
    engine.reset()

    # Declare all detected risks
    for risk in risks.keys():
        engine.declare(RiskFact(risk=risk))

    engine.run()

    # Remove duplicates for cleaner output
    if not engine.results:
        return ["No compliance obligations detected."]
    return sorted(list(set(engine.results)))
