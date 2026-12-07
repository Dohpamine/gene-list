import json

import click

from gene_list.gene_list import analyze_genes


@click.command()
@click.option(
    "--input",
    "input_file",
    required=True,
    type=click.Path(exists=True, dir_okay=False),
    help="Path to the input CSV file.",
)
def gene_list_cli(input_file):
    """Count unique genes in each group."""

    try:
        result = analyze_genes(input_file)
    except (ValueError, OSError) as error:
        raise click.ClickException(str(error))

    click.echo(json.dumps(result, indent=2))
