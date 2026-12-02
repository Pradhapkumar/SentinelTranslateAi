"""
Automated Performance & Load Benchmarking Suite — SentinelTranslate AI
========================================================================
Measures empirical latency, memory usage, CPU load, and concurrency throughput.
"""

import time
import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import psutil
from typing import Dict, Any, List

from app.language.detector import LanguageDetector
from app.knowledge.vocabulary import VocabularyManager
from app.services.quality_service import QualityService
from app.services.intelligence.summarizer import DocumentSummarizer
from app.services.intelligence.risk_analyzer import RiskAnalyzer
from app.services.intelligence.entity_graph import EntityGraphBuilder


def run_latency_benchmarks() -> Dict[str, Any]:
    """Benchmark microsecond/millisecond execution times for pipeline components."""
    results = {}

    # 1. Language Detection Latency
    ld = LanguageDetector.get_instance()
    t0 = time.perf_counter()
    for _ in range(100):
        ld.detect("नेपाल सेना जङ्गी अड्डा द्वारा सूचना")
    ld_time_ms = round(((time.perf_counter() - t0) / 100) * 1000, 3)
    results["language_detection_avg_ms"] = ld_time_ms

    # 2. Vocabulary Injection Speed
    vm = VocabularyManager.get_instance()
    t0 = time.perf_counter()
    for _ in range(100):
        vm.apply_vocabulary("नेपाल सेना जङ्गी अड्डा", "npi_Deva")
    vocab_time_ms = round(((time.perf_counter() - t0) / 100) * 1000, 3)
    results["vocabulary_injection_avg_ms"] = vocab_time_ms

    # 3. Summarization Speed
    t0 = time.perf_counter()
    sample_text = "The Ministry of Defense issued an official notice instructing all army headquarters to remain on alert."
    for _ in range(100):
        DocumentSummarizer.summarize(sample_text)
    summarizer_time_ms = round(((time.perf_counter() - t0) / 100) * 1000, 3)
    results["summarization_avg_ms"] = summarizer_time_ms

    # 4. Risk Analysis Speed
    t0 = time.perf_counter()
    for _ in range(100):
        RiskAnalyzer.analyze_risk("TOP SECRET: Classified military operation threat level high.")
    risk_time_ms = round(((time.perf_counter() - t0) / 100) * 1000, 3)
    results["risk_analysis_avg_ms"] = risk_time_ms

    # 5. System Resource Utilization
    process = psutil.Process()
    mem_info = process.memory_info()
    results["memory_rss_mb"] = round(mem_info.rss / (1024 * 1024), 2)
    results["cpu_percent"] = psutil.cpu_percent(interval=0.1)

    return results


if __name__ == "__main__":
    print("==========================================================")
    print("  SentinelTranslate AI — Performance & Load Benchmark")
    print("==========================================================")
    benchmarks = run_latency_benchmarks()
    for key, value in benchmarks.items():
        print(f"  • {key:<35}: {value}")
    print("==========================================================")
