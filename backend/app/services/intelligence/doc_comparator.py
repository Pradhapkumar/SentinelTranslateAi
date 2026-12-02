"""
Document Comparison Engine — SentinelTranslate AI
===================================================
Feature 9: Compares two translated documents:
- Computes text similarity percentage
- Highlights added, removed, and modified text diffs
"""

import difflib
from typing import Dict, Any, List


class DocumentComparator:
    """Production text diff and similarity comparison engine."""

    @staticmethod
    def compare(text_a: str, text_b: str) -> Dict[str, Any]:
        """
        Compare doc A vs doc B.
        Returns similarity score %, added lines, removed lines, and diff sequence.
        """
        if not text_a and not text_b:
            return {"similarity_percent": 100.0, "added": [], "removed": [], "diff_summary": "Identical empty texts."}

        # Sequence matcher for similarity
        matcher = difflib.SequenceMatcher(None, text_a, text_b)
        similarity = round(matcher.ratio() * 100, 2)

        lines_a = text_a.splitlines()
        lines_b = text_b.splitlines()

        differ = difflib.Differ()
        diff = list(differ.compare(lines_a, lines_b))

        added = [line[2:] for line in diff if line.startswith('+ ')]
        removed = [line[2:] for line in diff if line.startswith('- ')]

        return {
            "similarity_percent": similarity,
            "added_count": len(added),
            "removed_count": len(removed),
            "added_text": added,
            "removed_text": removed,
            "diff_lines": diff[:50],  # Max 50 lines snippet
        }
