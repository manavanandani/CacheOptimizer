import json
import logging
from typing import List, Dict, Generator
from pathlib import Path
from src.models import BuildEvent
from src.utils import parse_iso_datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EventProcessor:
    """High-throughput build event ingestion engine for CacheOptimizer."""
    
    def __init__(self, buffer_size: int = 1000):
        self.buffer_size = buffer_size
        self.processed_count = 0

    def stream_from_files(self, scan_files: List[Path]) -> Generator[BuildEvent, None, None]:
        """Lazy generator to process 3M+ build events without memory exhaustion."""
        for f in scan_files:
            try:
                with open(f, "r") as json_f:
                    data = json.load(json_f)
                    yield from self._process_scan_object(data)
            except Exception as e:
                logger.warning(f"Failed to process {f.name}: {e}")

    def _process_scan_object(self, scan: Dict) -> Generator[BuildEvent, None, None]:
        """Convert raw JSON scan object into BuildEvent stream."""
        build_id = scan.get("buildId", "unknown")
        agent_id = scan.get("agentId", "unknown")
        tasks = scan.get("tasks", [])
        
        for task in tasks:
            event = BuildEvent(
                task_path=task.get("taskPath", "unknown"),
                task_type=task.get("taskType", "unknown"),
                outcome=task.get("cacheOutcome", "MISS"),
                duration_ms=task.get("durationMs", task.get("duration", 0)),
                inputs_hash=task.get("inputsHash", ""),
                outputs_hash=task.get("outputsHash", ""),
                agent_id=agent_id,
                timestamp=parse_iso_datetime(task.get("timestamp")),
                build_id=build_id,
                miss_reason=task.get("cacheabilityReason", task.get("missReason")),
            )
            self.processed_count += 1
            yield event

    def summary(self):
        """Return total processed event stats."""
        return {
            "processed_events": self.processed_count,
            "status": "healthy" if self.processed_count > 0 else "idle"
        }
