import typer
from rich import print
from llm import generate_command, explain_command
from safety import is_safe
from utils import execute_command

app = typer.Typer()


@app.command()
def ask(query: str = typer.Argument(...)):
    print("[bold blue]Processing...[/bold blue]")

    cmd = generate_command(query)

    print("\n[bold green]Suggested Command:[/bold green]")
    print(cmd)

    
    if cmd == "DANGEROUS_COMMAND" or not is_safe(cmd):
        print("\n[bold red]High Risk Command Detected![/bold red]")
        raise typer.Exit()

    explanation = explain_command(cmd)
    print("\n[bold yellow]Explanation:[/bold yellow]")
    print(explanation)

    choice = input("\nExecute? (y/n/copy): ").lower()

    if choice == "y":
        execute_command(cmd)
    elif choice == "copy":
        print("Copy manually:", cmd)
    else:
        print("Cancelled.")


if __name__ == "__main__":
    app()