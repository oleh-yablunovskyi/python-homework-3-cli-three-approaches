import click

@click.group()
def cli() -> None:
    pass

@cli.command("say")
@click.option("--name", required=True, help="Person's name")
def say(name: str) -> None:
    if name and name[0].lower() == "p":
        click.echo("Name is not acceptable")
        return
    click.echo(name)

if __name__ == "__main__":
    cli()
