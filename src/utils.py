import hashlib
import json
import os
import sys
import yaml
from pathlib import Path
from typing import List, Dict, Optional, Any
from datetime import datetime
from rich.console import Console

console = Console()

def load_yaml(path: Path) -> Dict[str, Any]:
    """Load configuration from YAML file."""
    if not path.exists():
        return {}
    try:
        with open(path, "r") as f:
            return yaml.safe_load(f) or {}
    except Exception as e:
        console.print(f"[bold red]Error loading YAML {path}: {e}[/bold red]")
        return {}

def hash_dict(val: Dict[str, Any]) -> str:
    """Stable cryptographic hash of a dictionary."""
    serialized = json.dumps(val, sort_keys=True, separators=(',', ':'))
    return hashlib.sha256(serialized.encode()).hexdigest()

def ensure_dir(path: Path):
    """Ensure a directory exists, creating parents if necessary."""
    path.mkdir(parents=True, exist_ok=True)

def parse_iso_datetime(dt_str: Optional[str]) -> datetime:
    """Parse ISO 8601 datetime string, fallback to current time."""
    if not dt_str:
        return datetime.now()
    try:
        # Handle Zulu suffix
        if dt_str.endswith("Z"):
            dt_str = dt_str[:-1] + "+00:00"
        return datetime.fromisoformat(dt_str)
    except ValueError:
        return datetime.now()

def format_duration(ms: int) -> str:
    """Format milliseconds into a human-readable duration."""
    seconds = ms / 1000
    if seconds < 60:
        return f"{seconds:.2f}s"
    minutes = int(seconds // 60)
    rev_seconds = int(seconds % 60)
    return f"{minutes}m {rev_seconds}s"

class BuildScanLoader:
    """Specialized loader for Gradle and Bazel build scan JSON reports."""
    
    @staticmethod
    def load_from_dir(scandir: Path) -> List[Dict]:
        """Load all valid scan JSON files from a directory."""
        scans = []
        if not scandir.exists():
            return []
        
        for f in scandir.glob("*.json"):
            try:
                with open(f, "r") as json_f:
                    data = json.load(json_f)
                    if isinstance(data, dict) and (data.get("buildId") or data.get("tasks")):
                        scans.append(data)
            except Exception as e:
                console.print(f"[yellow]Skipping {f.name}: {e}[/yellow]")
        return scans
