"""
AI Insights Panel Engine — SentinelTranslate AI
================================================
Feature 15: Generates concise actionable insights for intelligence analysts.
"""

from typing import Dict, Any, List


class InsightsEngine:
    """Generates structured intelligence insights cards."""

    @staticmethod
    def generate_insights(
        category: str,
        entities: List[Dict[str, Any]],
        risk_level: str,
        trust_score: float,
        ocr_used: bool,
        specialized_terms: Dict[str, List[str]] = None,
    ) -> List[str]:
        """
        Generate bulleted insight cards.
        Returns list of string insight statements.
        """
        insights = []
        spec = specialized_terms or {}

        # Category & domain detection insights
        cat_lower = (category or "").lower()
        if "military" in cat_lower or "defense" in cat_lower or "Defense Terms" in spec or "Military Ranks" in spec:
            insights.append("Military document detected.")
        if "government" in cat_lower or "Government Departments" in spec:
            insights.append("Government notice detected.")
        if "stone inscriptions" in spec or "Stone Inscriptions" in spec or "Dynasties" in spec:
            insights.append("Historical inscription detected.")
        if "ancient" in cat_lower or "Ancient Words" in spec or "Kingdom Names" in spec:
            insights.append("Ancient terminology detected.")
        if "festivals" in cat_lower or "Festivals" in spec:
            insights.append("Festival names detected.")

        if "Government Departments" in spec:
            insights.append("Contains official department.")
        if "Military Ranks" in spec:
            insights.append("Contains military rank.")
        if "Border Terminology" in spec:
            insights.append("Contains border location.")

        # Default fallback category insight
        if category and not any("detected" in i for i in insights):
            insights.append(f"Identified document type as '{category}'.")

        # Entity insights
        if entities:
            org_count = sum(1 for e in entities if "ORG" in str(e.get("entity_type", "")).upper())
            person_count = sum(1 for e in entities if "PERSON" in str(e.get("entity_type", "")).upper())
            passport_count = sum(1 for e in entities if "PASSPORT" in str(e.get("entity_type", "")).upper())
            mil_count = sum(1 for e in entities if "MILITARY_UNIT" in str(e.get("entity_type", "")).upper())

            if org_count > 0:
                insights.append(f"Document references {org_count} organization(s).")
            if person_count > 0:
                insights.append(f"Document mentions {person_count} person name(s).")
            if passport_count > 0:
                insights.append("Contains passport / official identification number.")
            if mil_count > 0:
                insights.append("Contains military unit / defense force reference.")

        # Risk insight
        if risk_level == "High Risk":
            insights.append("High risk profile: Sensitive military or classified terminology detected.")
        elif risk_level == "Medium Risk":
            insights.append("Medium risk profile: Government or security terms identified.")

        # Trust score insight
        if trust_score >= 0.90:
            insights.append(f"High confidence execution (Trust Score: {round(trust_score*100, 1)}%).")
        elif trust_score < 0.75:
            insights.append("Low trust score. Human analyst review recommended.")

        if not ocr_used:
            insights.append("Processed directly from digital text layer without OCR errors.")

        return list(dict.fromkeys(insights))  # Deduplicate preserving order
