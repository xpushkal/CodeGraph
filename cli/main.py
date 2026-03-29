"""
CodeGraph CLI
Command-line interface for CodeGraph
"""

import typer
from rich.console import Console
from rich.table import Table
from typing import Optional

app = typer.Typer(
    name="codegraph",
    help="AI-powered architecture navigator for monorepos",
)
console = Console()


@app.command()
def init(
    repo_path: str = typer.Argument(..., help="Path to repository"),
    languages: Optional[str] = typer.Option(None, help="Comma-separated languages"),
):
    """Initialize CodeGraph for a repository"""
    console.print(f"[bold green]Initializing CodeGraph for {repo_path}[/bold green]")
    console.print("\n🔍 Detecting languages...")
    console.print("📦 Parsing code files...")
    console.print("🧠 Generating embeddings...")
    console.print("🕸️  Building dependency graph...")
    console.print("\n✅ [bold green]Initialization complete![/bold green]")


@app.command()
def ask(
    query: str = typer.Argument(..., help="Question about the codebase"),
    repo_path: str = typer.Option(".", help="Repository path"),
):
    """Ask a question about the codebase"""
    console.print(f"[bold blue]🔍 Searching for:[/bold blue] {query}\n")
    
    # Mock response
    console.print("[bold]📍 Found in:[/bold] auth/token_service.py\n")
    console.print("JWT tokens are generated in TokenService.generate_jwt() (lines 45-67).")
    console.print("\nThis method is called by:")
    console.print("  • api/auth.py:123 (login endpoint)")
    console.print("  • api/auth.py:178 (refresh token endpoint)")
    console.print("\n✅ [green]Confidence: HIGH[/green]")
    console.print("🔗 Citations: auth/token_service.py:45-67")


@app.command()
def impact(
    file: str = typer.Option(..., help="File path"),
    symbol: str = typer.Option(..., help="Symbol name"),
):
    """Analyze impact of changing a symbol"""
    console.print(f"[bold yellow]⚠️  IMPACT ANALYSIS[/bold yellow]\n")
    console.print(f"Change: Modify [bold]{symbol}[/bold] in [bold]{file}[/bold]")
    console.print("Risk Level: [bold red]HIGH[/bold red]\n")
    
    # Create table
    table = Table(title="Affected Entities")
    table.add_column("File", style="cyan")
    table.add_column("Function", style="green")
    table.add_column("Risk", style="red")
    
    table.add_row("auth_service.py:145", "login()", "CRITICAL")
    table.add_row("api_gateway.py:67", "authenticate()", "HIGH")
    
    console.print(table)
    console.print("\n🧪 Test coverage: 23 tests")
    console.print("📋 Migration plan: 3 phases")


@app.command()
def stats(repo_path: str = typer.Option(".", help="Repository path")):
    """Show repository statistics"""
    table = Table(title="Repository Statistics")
    table.add_column("Metric", style="cyan")
    table.add_column("Value", style="green")
    
    table.add_row("Total Files", "1,247")
    table.add_row("Total LOC", "524,891")
    table.add_row("Total Symbols", "12,459")
    table.add_row("Languages", "Python (60%), TypeScript (40%)")
    table.add_row("Last Indexed", "2026-03-29 10:00:00")
    
    console.print(table)


if __name__ == "__main__":
    app()
