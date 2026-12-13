from typing import Optional

import pytest
from flask.testing import FlaskClient

from server import app


@pytest.fixture
def client() -> FlaskClient:
    return app.test_client()


def test_server_info(client: FlaskClient) -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_data(as_text=True) == "My server"


def test_author(client: FlaskClient) -> None:
    response = client.get("/author")
    assert response.status_code == 200
    assert response.get_json() == {
        "name": "Слобожанов Василий",
        "course": 2,
        "group": "БПИ255",
    }


@pytest.mark.parametrize(
    "query, expected",
    [
        ("a=1&b=2", 3),
        ("a=-4&b=4", 0),
        ("a=0&b=-5", -5),
        ("a=1", None),
        ("b=2", None),
        ("a=text&b=2", None),
        ("a=1&b=1.5", None),
        ("a=&b=2", None),
    ],
)
def test_sum(client: FlaskClient, query: str, expected: Optional[int]) -> None:
    response = client.get(f"/sum?{query}")
    assert response.status_code == 200
    assert response.get_json() == {"sum": expected}
