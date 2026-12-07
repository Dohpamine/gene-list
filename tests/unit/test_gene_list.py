from io import StringIO

import pytest

from gene_list.gene_list import analyze_genes


def test_gene_counts():
    csv = StringIO(
        "genes,group\n"
        "CD68,A\n"
        "CD163,A\n"
        "CD3D,B\n"
    )

    result = analyze_genes(csv)

    assert result == {"gene_counts": {"A": 2, "B": 1}}


def test_duplicate_genes():
    csv = StringIO(
        "genes,group\n"
        "CD68,A\n"
        "CD68,A\n"
        "CD163,A\n"
    )

    result = analyze_genes(csv)

    assert result == {"gene_counts": {"A": 2}}


def test_missing_values():
    csv = StringIO(
        "genes,group\n"
        "CD68,A\n"
        ",A\n"
        "CD163,\n"
    )

    result = analyze_genes(csv)

    assert result == {"gene_counts": {"A": 1}}


def test_missing_columns():
    csv = StringIO("genes\nCD68\n")

    with pytest.raises(ValueError, match="Missing required columns"):
        analyze_genes(csv)


def test_empty_data():
    csv = StringIO("genes,group\n")

    with pytest.raises(ValueError, match="No valid gene records"):
        analyze_genes(csv)
