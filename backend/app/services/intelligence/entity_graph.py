"""
Entity Relationship Graph Engine — SentinelTranslate AI
=========================================================
Feature 5: Builds relationship networks connecting:
PERSON -> ORGANIZATION -> LOCATION -> DATE -> EVENT
Returns node & edge graph JSON payload compatible with frontend visualization.
"""

from typing import Dict, Any, List


class EntityGraphBuilder:
    """Builds node-edge network graphs from extracted entities."""

    @staticmethod
    def build_graph(entities: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Build JSON graph with nodes and directional edges.
        Returns {"nodes": List[dict], "edges": List[dict], "node_count": int, "edge_count": int}.
        """
        if not entities:
            return {"nodes": [], "edges": [], "node_count": 0, "edge_count": 0}

        nodes = []
        node_ids = set()

        for idx, ent in enumerate(entities):
            node_id = f"node_{idx + 1}"
            label = ent.get("text", f"Entity_{idx + 1}")
            group = str(ent.get("entity_type", "OTHER")).upper()

            if label not in node_ids:
                node_ids.add(label)
                nodes.append({
                    "id": node_id,
                    "label": label,
                    "group": group,
                    "type": ent.get("label", group),
                })

        # Connect consecutive nodes (PERSON -> ORG -> LOC -> DATE)
        edges = []
        for i in range(len(nodes) - 1):
            edges.append({
                "source": nodes[i]["id"],
                "target": nodes[i + 1]["id"],
                "relation": f"associated_with",
            })

        return {
            "nodes": nodes,
            "edges": edges,
            "node_count": len(nodes),
            "edge_count": len(edges),
        }
