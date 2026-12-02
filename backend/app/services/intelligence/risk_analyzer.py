"""
Risk Analysis Engine — SentinelTranslate AI
============================================
Feature 4: Scans translated documents for security risk indicators:
- Military terms
- Confidential / Restricted classifications
- Threat indicators
- Returns Risk Level (Low / Medium / High) + Explanation
"""

import re
from typing import Dict, Any, List


class RiskAnalyzer:
    """Production threat & document risk classifier."""

    HIGH_RISK_TERMS = [
        "top secret", "confidential", "restricted", "classified", "military operation",
        "attack", "weapon", "defense intelligence", "ammunition", "deployment",
        "threat level", "security alert"
    ]

    MEDIUM_RISK_TERMS = [
        "army", "headquarters", "regiment", "police", "customs border",
        "passport number", "national id", "diplomatic", "sensitive"
    ]

    @staticmethod
    def analyze_risk(text: str) -> Dict[str, Any]:
        """
        Analyze text for security risks and classifications.
        Returns {"risk_level": str, "explanation": str, "flagged_terms": List[str]}.
        """
        if not text:
            return {
                "risk_level": "Low Risk",
                "explanation": "No sensitive terms or security indicators detected.",
                "flagged_terms": [],
            }

        text_lower = text.lower()
        high_flagged = [t for t in RiskAnalyzer.HIGH_RISK_TERMS if t in text_lower]
        medium_flagged = [t for t in RiskAnalyzer.MEDIUM_RISK_TERMS if t in text_lower]

        flagged = list(set(high_flagged + medium_flagged))

        if high_flagged:
            risk_level = "High Risk"
            explanation = f"High risk security indicators detected ({len(high_flagged)} terms including '{high_flagged[0]}'). Document contains restricted or defense-related terminology."
        elif medium_flagged:
            risk_level = "Medium Risk"
            explanation = f"Medium risk indicators detected ({len(medium_flagged)} terms including '{medium_flagged[0]}'). Document contains government, military, or identity terms."
        else:
            risk_level = "Low Risk"
            explanation = "Low risk profile. Standard public or unclassified document structure."

        return {
            "risk_level": risk_level,
            "explanation": explanation,
            "flagged_terms": flagged,
        }
