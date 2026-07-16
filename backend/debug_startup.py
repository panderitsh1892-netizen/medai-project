import sys
import time

print("1. Starting debug check...")

print("2. Setting environment overrides...")
import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["TOKENIZERS_PARALLELISM"] = "false"

print("3. Attempting to import app.main (FastAPI app)...")
try:
    import app.main
    print("4. SUCCESS: app.main imported without freezing!")
except Exception as e:
    print(f"❌ ERROR during import: {e}")