import pytest
from datetime import datetime
from src.analyzer import CacheAnalyzer
from src.models import BuildEvent

def test_cache_analyzer_hit_rate():
    # Mock some build scan data
    scans = [
        {
            "buildId": "build-hit",
            "agentId": "runner-1",
            "tasks": [
                {"taskPath": ":app:compileDebugKotlin", "cacheOutcome": "HIT", "durationMs": 1000},
                {"taskPath": ":core:compileDebugKotlin", "cacheOutcome": "HIT", "durationMs": 500},
            ]
        },
        {
            "buildId": "build-miss",
            "agentId": "runner-2",
            "tasks": [
                {"taskPath": ":app:compileDebugKotlin", "cacheOutcome": "MISS", "durationMs": 10000, "cacheabilityReason": "INPUTS_CHANGED"},
                {"taskPath": ":core:compileDebugKotlin", "cacheOutcome": "HIT", "durationMs": 500},
            ]
        }
    ]
    
    analyzer = CacheAnalyzer(scans)
    report = analyzer.run()
    
    assert report.total_builds == 2
    assert report.total_tasks == 4
    assert report.hit_rate == 75.0
    assert report.top_miss_reasons == {"INPUTS_CHANGED": 1}
    assert report.top_offending_modules[0]["module"] == "app"

def test_empty_scans():
    analyzer = CacheAnalyzer([])
    report = analyzer.run()
    assert report.total_tasks == 0
    assert report.hit_rate == 0.0

def test_recommendation_generation():
    # Misses with INPUTS_CHANGED should trigger a specific recommendation
    scans = [
        {
            "tasks": [
                {"taskPath": ":core:compile", "cacheOutcome": "MISS", "cacheabilityReason": "INPUTS_CHANGED"}
            ] * 20
        }
    ]
    
    analyzer = CacheAnalyzer(scans)
    report = analyzer.run()
    
    assert any("INPUTS_CHANGED" in r for r in report.recommendations)
