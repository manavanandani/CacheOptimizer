import click
import sys
from pathlib import Path
from datetime import datetime
from rich.console import Console
from src.utils import load_yaml, BuildScanLoader
from src.analyzer import CacheAnalyzer
from src.reporter import CacheReporter
from src.validator import HermeticValidator
from src.poison_detector import PoisonDetector

console = Console()

@click.group()
@click.version_option()
def main():
    """CacheOptimizer — Distributed build cache diagnostics and reliability tool."""
    pass

@main.command()
@click.option("--scandir", "-s", type=click.Path(exists=True), help="Directory containing build scan JSONs.")
@click.option("--output", "-o", type=click.Path(), help="Output path for the analysis report (file or stdout).")
@click.option("--days", "-d", type=int, default=30, help="Window for analysis (default: 30 days).")
def analyze(scandir, output, days):
    """Analyze build scans for cache miss patterns and trends."""
    if not scandir:
        console.print("[bold red]Error: --scandir is required.[/bold red]")
        sys.exit(1)
        
    console.print(f"[bold cyan]Analyzing build scans from {scandir}...[/bold cyan]")
    scans = BuildScanLoader.load_from_dir(Path(scandir))
    
    if not scans:
        console.print("[bold yellow]No valid build scans found.[/bold yellow]")
        return
        
    analyzer = CacheAnalyzer(scans, window_days=days)
    report = analyzer.run()
    
    reporter = CacheReporter(report)
    reporter.write(output)
    
@main.command()
@click.option("--config", "-c", type=click.Path(exists=True), help="Path to default_config.yaml.")
@click.option("--strict", is_flag=True, help="Fail on any hermeticity warning (CI mode).")
def validate(config, strict):
    """Validate the current environment for build hermeticity."""
    cfg_data = load_yaml(Path(config or "config/default_config.yaml"))
    
    validator = HermeticValidator(cfg_data, strict=strict)
    success = validator.run()
    
    if not success and strict:
        console.print("[bold red]Hermeticity validation failed in --strict mode.[/bold red]")
        sys.exit(1)

@main.command()
@click.option("--scandir", "-s", type=click.Path(exists=True), help="Directory with build scans.")
@click.option("--output", "-o", type=click.Path(), help="Path to write poison detection events.")
def detect_poison(scandir, output):
    """Detect cache poisoning across independent build agents."""
    scans = BuildScanLoader.load_from_dir(Path(scandir))
    
    detector = PoisonDetector(scans)
    events = detector.run()
    
    if events:
        console.print(f"[bold red]Found {len(events)} potential poisoning events![/bold red]")
        if output:
            detector.save_report(Path(output))
    else:
        console.print("[bold green]No poisoning detected across analyzed builds.[/bold green]")

@main.command()
@click.option("--output", "-o", type=click.Path(), help="Output path for report.")
def report(output):
    """Alias for a summary health report across all data."""
    # Logic for overall health report
    pass

if __name__ == "__main__":
    main()
