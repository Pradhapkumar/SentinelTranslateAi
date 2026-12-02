"""
Memory stability test — SentinelTranslate AI
"""

import psutil
from app.language.detector import LanguageDetector
from app.ner.extractor import NERExtractor


def test_memory_stability_repeated_calls():
    process = psutil.Process()
    mem_before = process.memory_info().rss

    detector = LanguageDetector.get_instance()
    ner = NERExtractor.get_instance()

    for _ in range(50):
        detector.detect("नेपाल सरकारको आधिकारिक सूचना जारी गरिएको छ।")
        ner.extract("Government of Nepal passport number A1234567 issued in Kathmandu.")

    mem_after = process.memory_info().rss
    diff_mb = (mem_after - mem_before) / (1024 * 1024)

    # Assert memory growth is within acceptable bounds (< 150 MB delta)
    assert diff_mb < 150.0
