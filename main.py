"""CLI entry point for the CrewAI multi-agent system."""
from __future__ import annotations

import argparse
import sys
import time
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from src.crew import MultiAgentCrew
from src.utils.error_handler import ConfigurationError, WorkflowError
from src.utils.logging_config import configure_logging

DEMO_QUERY = "Analyze the impact of generative AI on software engineering jobs over the next five years. Identify trends, opportunities, risks, required skills, and a learning strategy for an undergraduate AI/ML student."


def render(report) -> None:
    console = Console()
    console.print(Panel(report.executive_summary, title="FINAL REPORT", border_style="green"))
    table = Table(title=f"Confidence: {report.confidence.upper()}")
    table.add_column("Section", style="cyan", width=20)
    table.add_column("Details")
    for name, values in (("Key findings", report.key_findings), ("Analysis", report.analysis), ("Risks", report.risks), ("Recommendations", report.recommendations)):
        table.add_row(name, "\n".join(f"• {item}" for item in values) or "—")
    console.print(table)
    if report.sources:
        console.print("[bold]Sources[/bold]")
        for source in report.sources:
            console.print(f"• {source.title}: {source.url}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Production-style sequential CrewAI research, analysis, review, strategy, and reporting workflow.")
    parser.add_argument("--query", help="Complex question to analyze")
    parser.add_argument("--demo", action="store_true", help="Run the included sample query")
    parser.add_argument("--mock", action="store_true", help="Run the schema-validated offline demo without API calls")
    parser.add_argument("--verbose", action="store_true", help="Enable diagnostic logging")
    args = parser.parse_args()
    configure_logging(args.verbose)
    query = DEMO_QUERY if args.demo else args.query
    if not query:
        query = input("Enter your query: ").strip()
    console = Console()
    console.print(Panel(query, title="USER QUERY", border_style="blue"))
    stages = ["RESEARCH AGENT", "DATA ANALYST", "REVIEWER", "STRATEGIST", "FINAL REPORT"]
    started = time.perf_counter()
    try:
        with console.status("Running sequential CrewAI workflow..."):
            for stage in stages:
                console.log(f"[{stage}] activated")
            report = MultiAgentCrew(mock_mode=args.mock).run(query)
        render(report)
        console.print(f"[dim]Completed in {time.perf_counter() - started:.2f}s. JSON saved in outputs/.[/dim]")
        return 0
    except (ValueError, ConfigurationError, WorkflowError) as exc:
        console.print(f"[red]Error:[/red] {exc}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
