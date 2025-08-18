import pytest
from src.poison_detector import PoisonDetector

def test_poison_detector_finds_divergence():
    # Mock some build scan data with same inputs but different outputs
    scans = [
        {
            "buildId": "build-a",
            "agentId": "runner-1",
            "tasks": [
                {"taskPath": ":app:compile", "inputsHash": "input-hash-1", "outputsHash": "output-hash-clean"}
            ]
        },
        {
            "buildId": "build-b",
            "agentId": "runner-2",
            "tasks": [
                {"taskPath": ":app:compile", "inputsHash": "input-hash-1", "outputsHash": "output-hash-dirty"}
            ]
        }
    ]
    
    detector = PoisonDetector(scans)
    events = detector.run()
    
    assert len(events) == 1
    assert events[0]["inputs_hash"] == "input-hash-1"
    assert len(events[0]["versions"]) == 2
    
def test_clean_scans_no_poison():
    # Identical inputs producing identical outputs
    scans = [
        {
            "tasks": [{"inputsHash": "h1", "outputsHash": "out1"}]
        },
        {
            "tasks": [{"inputsHash": "h1", "outputsHash": "out1"}]
        }
    ]
    
    detector = PoisonDetector(scans)
    events = detector.run()
    assert len(events) == 0

def test_poison_detector_multiple_agents():
    # Multiple hits on multiple agents vs a single miss/dirty result
    scans = [
        {"tasks": [{"inputsHash": "h1", "outputsHash": "v1"}], "agentId": "a1"},
        {"tasks": [{"inputsHash": "h1", "outputsHash": "v1"}], "agentId": "a2"},
        {"tasks": [{"inputsHash": "h1", "outputsHash": "v2"}], "agentId": "a3"},
    ]
    
    detector = PoisonDetector(scans)
    events = detector.run()
    assert len(events) == 1
    assert len(events[0]["versions"]) == 2
    assert "v1" in [v["outputs_hash"] for v in events[0]["versions"]]
    assert "v2" in [v["outputs_hash"] for v in events[0]["versions"]]
