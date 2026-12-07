# Gene Group Analyzer

A simple bioinformatics tool for counting unique genes in different functional groups.

## Dataset

The public CSV contains 243 gene records across four groups: ECM, chemokine, growth, and immune.

[Data source](https://github.com/Jinen22/scRNA-PDAC-CC/blob/main/cellphonedb_gene.csv)

## Features

- CSV validation and duplicate removal
- Gene count by group
- Interactive table and bar chart
- Automated testing

## Usage

Clone the repository and start the application:

`git clone https://github.com/Dohpamine/gene-list.git`

`cd gene-list`

`docker compose up --build`

- Frontend: http://localhost:8501
- API: http://localhost:8000/docs

## CLI

`gene_list --input data/cellphonedb_gene.csv`

## Testing

`python -m pytest -v`

## Project Links

- [Backend](https://github.com/Dohpamine/gene-list)
- [Frontend](https://github.com/Dohpamine/gene-list-frontend)
- [Docker Hub](https://hub.docker.com/r/dohpamine/gene_list)

## Version

Backend: v0.2.0

Frontend: v1.0.0
