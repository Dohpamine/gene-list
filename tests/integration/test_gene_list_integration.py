import json

from click.testing import CliRunner

from gene_list.scripts.gene_list_script import gene_list_cli


def test_cli_valid_csv(tmp_path):
    csv = tmp_path / "valid.csv"
    csv.write_text("genes,group\nCD68,A\nCD163,A\nCD3D,B\n")

    runner = CliRunner()

    result = runner.invoke(
        gene_list_cli,
        ["--input", str(csv)],
    )

    assert result.exit_code == 0
    assert json.loads(result.output) == {
        "gene_counts": {"A": 2, "B": 1}
    }


def test_cli_invalid_csv(tmp_path):
    csv = tmp_path / "invalid.csv"
    csv.write_text("genes\nCD68\n")

    runner = CliRunner()

    result = runner.invoke(
        gene_list_cli,
        ["--input", str(csv)],
    )

    assert result.exit_code != 0
    assert "Missing required columns" in result.output
