import typer
from rich import print
from llm import generate_command, explain_command
from safety import is_safe
from utils import execute_command

app = typer.Typer()


@app.command()
def ask(query: str):
    print("[bold blue]Processing...[/bold blue]")

    cmd = generate_command(query)

    print("\n[bold green]Suggested Command:[/bold green]")
    print(cmd)

    explanation = explain_command(cmd)
    print("\n[bold yellow]Explanation:[/bold yellow]")
    print(explanation)

    # Safety check
    if cmd=="DANGEROUS_COMMAND" or not is_safe(cmd):
        print("\n[bold red] Unsafe command detected! Blocked.[/bold red]")
        raise typer.Exit()

    choice = input("\nExecute? (y/n/copy): ").lower()

    if choice == "y":
        execute_command(cmd)
    elif choice == "copy":
        print("Copy manually:", cmd)
    else:
        print("Cancelled.")


if __name__ == "__main__":
    app()