import typer
from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

app = typer.Typer(
    help="A command-line companion for exploring and understanding Linux commands.",
    no_args_is_help=False,
)

console = Console()

VERSION = "0.1.0"


@app.callback(invoke_without_command=True)
def main(
    ctx: typer.Context,
    version: bool = typer.Option(
        False,
        "--version",
        "-v",
        help="Show the NUX version.",
    ),
):
    if version:
        console.print(f"[bold green]NUX[/bold green] version {VERSION}")
        raise typer.Exit()

    if ctx.invoked_subcommand is not None:
        return

    hero_text = (
        "[bold green]NUX[/bold green] [dim]• Linux Command Companion[/dim]\n"
        "[italic]Understand your system. Master your terminal.[/italic]"
    )

    console.print()
    console.print(
        Panel(
            hero_text,
            border_style="green",
            box=box.ROUNDED,
            padding=(1, 4),
            expand=False,
        )
    )

    console.print("\n[bold]Available Commands[/bold]\n")

    commands = Table(
        box=box.SIMPLE_HEAVY,
        show_header=True,
        header_style="bold green",
        show_edge=False,
        pad_edge=False,
    )

    commands.add_column("Command", style="bold green", no_wrap=True)
    commands.add_column("Description")
    commands.add_column("Example", style="dim")

    commands.add_row("explore", "Browse Linux commands", "nux explore network")
    commands.add_row("search", "Find a Linux command", "nux search memory")
    commands.add_row("explain", "Understand a command", "nux explain 'tar -czvf'")
    commands.add_row("task", "Find commands for a task", "nux task 'check disk space'")
    commands.add_row("compare", "Compare Linux commands", "nux compare htop btop")

    console.print(commands)

    console.print(
        "\n[dim]Run 'nux --help' for general help or "
        "'nux <command> --help' for command details.[/dim]\n"
    )


if __name__ == "__main__":
    app()