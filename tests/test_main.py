import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import triage


def test_triage_routes():
    assert triage("service is down")['priority'] == 'high'
    assert triage("refund please")['queue'] == 'billing'
    assert triage("how do I export?")['queue'] == 'general'
