import sys
import os

# Add the project root to sys.path so backend module resolves
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from backend.services.election_service import get_response

print("\n--- INITIATING FORCED GROQ TEST ---")
res = get_response("hello")
print("--- RAW RESULT ---")
print(res)
print("-----------------------------------\n")
