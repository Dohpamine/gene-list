from fastapi.testclient import TestClient

from gene_list.api import app


client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict_valid_csv():
    csv = b"genes,group\nCD68,A\nCD163,A\nCD3D,B\n"

    response = client.post(
        "/predict",
        files={"file": ("valid.csv", csv, "text/csv")},
    )

    assert response.status_code == 200
    assert response.json() == {
        "gene_counts": {"A": 2, "B": 1}
    }


def test_predict_invalid_csv():
    csv = b"genes\nCD68\n"

    response = client.post(
        "/predict",
        files={"file": ("invalid.csv", csv, "text/csv")},
    )

    assert response.status_code == 422
    assert "Missing required columns" in response.json()["detail"]
