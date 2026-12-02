"""
Unit tests for ModelManager — SentinelTranslate AI
"""

import pytest
from app.core.model_manager import ModelManager


def test_model_manager_singleton():
    mgr1 = ModelManager.get_instance()
    mgr2 = ModelManager.get_instance()
    assert mgr1 is mgr2


def test_model_manager_warmup_and_health():
    mgr = ModelManager.get_instance()
    mgr.warmup_all_models()

    health = mgr.get_system_health()
    assert health["status"] == "healthy"
    assert "cpu_percent" in health
    assert "ram_percent" in health
    assert health["models_loaded"] >= 6
