import typer

app = typer.Typer()


@app.command()
def main():
    print("hello, world")


if __name__ == "__main__":  # pragma: no cover
    app()
