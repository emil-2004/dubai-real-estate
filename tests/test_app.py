import pytest
from app import app, PROPERTIES


@pytest.fixture
def client():
    """Create a Flask test client."""
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_index_returns_all_properties(client):
    response = client.get("/")
    assert response.status_code == 200
    for prop in PROPERTIES:
        assert prop["title"].encode() in response.data
        assert prop["price_formatted"].encode() in response.data
        assert prop["agent"]["name"].encode() in response.data


def test_index_filter_by_community(client):
    response = client.get("/?community=Palm+Jumeirah")
    assert response.status_code == 200
    assert b"Signature Beachfront Villa" in response.data
    assert b"Golf Course Estate Mansion" not in response.data


def test_index_filter_by_type(client):
    response = client.get("/?type=Penthouse")
    assert response.status_code == 200
    assert b"Skyline Marina Penthouse" in response.data
    assert b"Signature Beachfront Villa" not in response.data


def test_index_filter_by_max_price(client):
    response = client.get("/?max_price=15000000")
    assert response.status_code == 200
    assert b"Burj View Modern Townhouse" in response.data
    assert b"Golf Course Estate Mansion" not in response.data


def test_index_filter_no_matches(client):
    response = client.get("/?community=Palm+Jumeirah&max_price=1000000")
    assert response.status_code == 200
    assert b"No properties match your selected filters." in response.data


def test_property_detail_page(client):
    prop = PROPERTIES[0]
    response = client.get(f"/property/{prop['id']}")
    assert response.status_code == 200
    assert prop["title"].encode() in response.data
    assert prop["price_formatted"].encode() in response.data
    assert prop["agent"]["name"].encode() in response.data
    assert prop["agent"]["email"].encode() in response.data
    assert prop["agent"]["rera_brn"].encode() in response.data


def test_property_detail_not_found(client):
    response = client.get("/property/999")
    assert response.status_code == 404
