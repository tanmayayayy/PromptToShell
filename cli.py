import typer
from main import ask

app = typer.Typer()

app.command()(ask)

if __name__== '__main__':
    app()