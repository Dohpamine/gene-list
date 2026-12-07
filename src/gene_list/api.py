from fastapi import FastAPI, File, HTTPException, UploadFile

from gene_list.gene_list import analyze_genes


app = FastAPI(title="Gene List Analysis API")


@app.get("/health")
def health():
    """Check whether the API is running."""
    return {"status": "ok"}


@app.post("/predict")
def predict(file: UploadFile = File(...)):
    """Count unique genes in each group."""

    try:
        return analyze_genes(file.file)

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=f"{file.filename}: {error}",
        ) from error
