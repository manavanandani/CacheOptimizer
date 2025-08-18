import pytest
from pathlib import Path
from datetime import datetime
from src.models import CacheReport
from src.reporter import CacheReporter

def test_save_markdown(tmp_path):
    # Mock report
    report = CacheReport(
        generated_at=datetime.now(),
        total_builds=5,
        total_tasks=100,
        hit_rate=85.0,
        avg_duration_reduction=61.0,
        top_miss_reasons={"INPUTS_CHANGED": 10},
        top_offending_modules=[{"module": "app", "misses": 8}],
        recommendations=["Improve core library cacheability."]
    )
    
    output_f = tmp_path / "report.md"
    reporter = CacheReporter(report)
    reporter.save_markdown(output_f)
    
    assert output_f.exists()
    content = output_f.read_text()
    
    assert "# Cache Analysis Health Report" in content
    assert "85.0%" in content
    assert "**61.0%**" in content
    assert "| `INPUTS_CHANGED` | 10 |" in content
    assert "## 📦 Offending Modules" in content

def test_print_to_console(monkeypatch, capfd):
    # Mock report
    report = CacheReport(
        generated_at=datetime.now(),
        total_builds=1,
        total_tasks=10,
        hit_rate=100.0,
        avg_duration_reduction=0,
        top_miss_reasons={},
        top_offending_modules=[],
        recommendations=[]
    )
    
    reporter = CacheReporter(report)
    reporter.print_to_console()
    
    captured = capfd.readouterr()
    assert "CacheOptimizer — Build Data Analysis Summary" in captured.out
    assert "Overall Metrics" in captured.out
