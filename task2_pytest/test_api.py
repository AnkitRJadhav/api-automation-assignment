import time
import pytest
from jsonschema import validate
from schemas import post_schema

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_response_time(api_client):
    start = time.time()
    response = api_client.get(f"{BASE_URL}/posts")
    end = time.time()

    assert response.status_code == 200
    assert (end - start) < 2


def test_schema_validation(api_client):
    response = api_client.get(f"{BASE_URL}/posts")
    post = response.json()[0]

    validate(instance=post, schema=post_schema)


@pytest.mark.parametrize("endpoint", ["/posts", "/comments", "/users"])
def test_multiple_endpoints(api_client, endpoint):
    response = api_client.get(f"{BASE_URL}{endpoint}")
    assert response.status_code == 200
