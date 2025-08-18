import pytest
import json
from pathlib import Path
from src.event_processor import EventProcessor

def test_stream_from_files(tmp_path):
    # Setup some test data
    scan_1 = {
        "buildId": "b1",
        "tasks": [{"taskPath": ":app:1", "durationMs": 100}]
    }
    scan_2 = {
        "buildId": "b2",
        "tasks": [
            {"taskPath": ":core:1", "durationMs": 10},
            {"taskPath": ":core:2", "durationMs": 20},
        ]
    }
    
    # Path setup
    p1 = tmp_path / "scan1.json"
    p2 = tmp_path / "scan2.json"
    p1.write_text(json.dumps(scan_1))
    p2.write_text(json.dumps(scan_2))
    
    # Run processor
    processor = EventProcessor(buffer_size=1)
    events = list(processor.stream_from_files([p1, p2]))
    
    # Validation
    assert len(events) == 3
    assert events[0].build_id == "b1"
    assert events[1].build_id == "b2"
    assert events[1].task_path == ":core:1"
    assert events[2].task_path == ":core:2"
    
    summary = processor.summary()
    assert summary["processed_events"] == 3
    assert summary["status"] == "healthy"

def test_stream_corrupt_files(tmp_path, caplog):
    # Setup some test data - some corrupt
    p1 = tmp_path / "good.json"
    p2 = tmp_path / "corrupt.json"
    p1.write_text(json.dumps({"buildId": "b1", "tasks": []}))
    p2.write_text("NOT JSON")
    
    processor = EventProcessor()
    events = list(processor.stream_from_files([p1, p2]))
    
    # Validation
    assert "Failed to process" in caplog.text
    assert len(events) == 0
