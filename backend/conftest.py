import os

# Ensure protobuf compatibility for PaddleOCR before any test suite module loads
os.environ["PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION"] = "python"
