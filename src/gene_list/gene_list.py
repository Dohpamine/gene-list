"""Gene group analysis module."""

import pandas as pd

def analyze_genes(file):
    """Count unique genes in each group."""

    df = pd.read_csv(file, dtype=str)

    if not {"genes", "group"}.issubset(df.columns):
        raise ValueError("Missing required columns")

    df = df.dropna(subset=["genes", "group"]).drop_duplicates()

    if df.empty:
        raise ValueError("No valid gene records")

    gene_counts = df.groupby("group")["genes"].nunique()

    return {"gene_counts": gene_counts.to_dict()}
