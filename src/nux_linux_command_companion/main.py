import typer
from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markup import escape
from rich.prompt import Prompt
from nux_linux_command_companion.command_service import (
    find_command,
    search_command,
    explore_commands,
    get_categories,
    get_command_dna,
)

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


def create_table(title: str, *columns: str) -> Table:
    table = Table(
        title=title,
        title_style="bold green",
        title_justify="left",
        box=box.ROUNDED,
        border_style="green",
        header_style="bold green",
        expand=True,
    )

    for index, column in enumerate(columns):
        table.add_column(
            column,
            style="bold green" if index == 0 else "white",
        )

    return table


@app.command()
def explain(name: str):
    command = find_command(name)

    if command is None:
        console.print(f"[red]Command '{escape(name)}' not found.[/red]")
        raise typer.Exit(code=1)

    console.print(
        Panel(
            f"[bold green]{escape(command['name'])}[/bold green]\n"
            f"{escape(command['description'])}\n\n"
            f"[bold]Syntax:[/bold] {escape(command['syntax'])}",
            title="Command Explanation",
            border_style="green",
        )
    )

    sections = [
        ("Options", "Flag", "Description", "options", "flag"),
        ("Examples", "Usage", "Description", "examples", "usage"),
    ]

    for title, first_col, second_col, key, value_key in sections:
        items = command.get(key, [])

        if not items:
            continue

        table = create_table(title, first_col, second_col)

        for item in items:
            table.add_row(
                escape(item[value_key]),
                escape(item["description"]),
            )

        console.print(table)

@app.command()
def search(keyword: str):
    result = search_command(keyword)

    if not result:
        console.print(f"[red]No commands found for '{escape(keyword)}'.[/red]")
        raise typer.Exit(code=1)

    table = create_table(
        "Search Results",
        "Command",
        "Category",
        "Description",
    )

    for command in result:
        table.add_row(
            escape(command["name"]),
            escape(command["category"]),
            escape(command["description"]),
        )

    console.print(table)

@app.command()
def explore(
    category: str | None = typer.Argument(default=None)
):
    if category is None:
        categories = get_categories()

        table = create_table("Available Categories", "No.", "Category")

        for index, category_name in enumerate(categories, start=1):
            table.add_row(str(index), escape(category_name))

        console.print(table)

        choices = [str(i) for i in range(1, len(categories) + 1)]

        choice = Prompt.ask(
            "Select a category",
            choices=choices,
        )

        category = categories[int(choice) - 1]
        
    result = explore_commands(category)

    if not result:
        console.print(
            f"[red]No commands found in category '{escape(category)}'.[/red]"
        )
        raise typer.Exit(code=1)

    table = create_table(
        "Explore Commands",
        "Command",
        "Description",
    )

    for command in result:
        table.add_row(
            escape(command["name"]),
            escape(command["description"]),
        )
    console.print(table)


@app.command()
def dna(name : str):
    result = get_command_dna(name)

    if result is None:
        console.print(f"[red]Command '{escape(name)}' not found.[/red]")
        raise typer.Exit(code=1)

    if not result:
        console.print(f"[yellow]No DNA information available for '{escape(name)}'.[/yellow]")
        raise typer.Exit()

    table = create_table(
        f"Command DNA: {name}",
        "Part",
        "Meaning",
    )

    for item in result:
        table.add_row(
            escape(item["part"]),
            escape(item["meaning"]),
        )

    console.print(table)


if __name__ == "__main__":
    app()