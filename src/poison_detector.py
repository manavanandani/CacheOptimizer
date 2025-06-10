import json
from typing import List, Dict, Any, Tuple
from collections import defaultdict
from pathlib import Path
from rich.console import Console
from rich.table import Table

console = Console()

class PoisonDetector:
    """Poison Detection Engine for CacheOptimizer."""
    
    def __init__(self, raw_scans: List[Dict]):
        self.raw_scans = raw_scans
        self.poison_events: List[Dict] = []
        # Mapping: inputs_hash -> {outputs_hash -> [agent_ids, build_ids]}
        self.fingerprints: Dict[str, Dict[str, List[Tuple[str, str]]]] = defaultdict(lambda: defaultdict(list))

    def run(self) -> List[Dict]:
        """Examine task fingerprints across concurrent agents and detect inconsistencies."""
        console.print("[bold cyan]Analyzing task fingerprints for cache poisoning...[/bold cyan]")
        
        self._ingest_fingerprints()
        self._detect_divergence()
        
        if self.poison_events:
            self._display_events()
            
        return self.poison_events

    def _ingest_fingerprints(self):
        """Build map of inputs_hash to unique output_hashes."""
        for scan in self.raw_scans:
            build_id = scan.get("buildId", "unknown")
            agent_id = scan.get("agentId", "unknown")
            tasks = scan.get("tasks", [])
            
            for task in tasks:
                i_hash = task.get("inputsHash")
                o_hash = task.get("outputsHash")
                if i_hash and o_hash:
                    self.fingerprints[i_hash][o_hash].append((agent_id, build_id))

    def _detect_divergence(self):
        """Flag any inputs_hash that produced more than one unique outputs_hash."""
        for i_hash, out_map in self.fingerprints.items():
            if len(out_map) > 1:
                event = {
                    "inputs_hash": i_hash,
                    "versions": [
                        {
                            "outputs_hash": o_hash,
                            "agents": list(set(a for a, b in info)),
                            "builds": list(set(b for a, b in info))
                        } for o_hash, info in out_map.items()
                    ]
                }
                self.poison_events.append(event)

    def _display_events(self):
        """Beautifully display detected cache poisoning events."""
        table = Table(title="CRITICAL: Cache Poisoning Detected", style="red")
        table.add_column("Inputs Hash", style="magenta")
        table.add_column("Divergent Versions", justify="center")
        table.add_column("Affected Agents", style="yellow")
        
        for event in self.poison_events:
            agents = set()
            for v in event["versions"]:
                agents.update(v["agents"])
            
            table.add_row(
                event["inputs_hash"][:12],
                str(len(event["versions"])),
                ", ".join(list(agents)[:5])
            )
        
        console.print(table)

    def save_report(self, path: Path):
        """Save poisoning events as a JSON report for analysis and quarantine."""
        with open(path, "w") as f:
            json.dump(self.poison_events, f, indent=2)
        console.print(f"[bold green]Poisoning report saved to {path}[/bold green]")
