import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.services.election_service import get_response

def test_registration():
    response = get_response("how to register")
    assert any("Voter Registration" in line for line in response), "Registration intent failed"

def test_timeline():
    response = get_response("timeline")
    assert any("Election Timeline" in line for line in response), "Timeline intent failed"

def test_guided_mode():
    response = get_response("start")
    assert any("Welcome" in line for line in response), "Guided mode failed"

def test_ai_fallback():
    res = get_response("Explain elections briefly")
    assert isinstance(res, list), "AI fallback must return a list of strings"

def test_empty_input():
    res = get_response("")
    assert len(res) > 0, "Empty input should be handled gracefully"

if __name__ == "__main__":
    test_registration()
    test_timeline()
    test_guided_mode()
    test_ai_fallback()
    test_empty_input()
    print("✅ All tests passed successfully!")
