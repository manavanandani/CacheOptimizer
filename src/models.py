from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict, Optional

@dataclass
class BuildEvent:
    """Represents a single build task execution event."""
    task_path: str
    task_type: str
    outcome: str  # HIT | MISS | EXECUTED_NON_CACHEABLE
    duration_ms: int
    inputs_hash: str
    outputs_hash: str
    agent_id: str
    timestamp: datetime
    build_id: str
    miss_reason: Optional[str] = None
    module: str = ""

    def __post_init__(self):
        # Extract module from task path (:app:compileDebugKotlin -> app)
        if self.task_path.startswith(":"):
            parts = self.task_path[1:].split(":")
            if len(parts) > 0:
                self.module = parts[0]
        else:
            self.module = "root"

@dataclass
class CacheEntry:
    """Represents an entry in the distributed build cache."""
    key: str  # inputs_hash
    task_path: str
    outputs_hash: str
    stored_at: datetime
    agent_id: str
    size_bytes: int = 0

@dataclass
class CacheReport:
    """Final analysis report for build cache health."""
    generated_at: datetime
    total_builds: int
    total_tasks: int
    hit_rate: float
    avg_duration_reduction: float
    top_miss_reasons: Dict[str, int]
    top_offending_modules: List[Dict[str, int]]
    poisoning_events: List[Dict] = field(default_factory=list)
    recommendations: List[str] = field(default_factory=list)
