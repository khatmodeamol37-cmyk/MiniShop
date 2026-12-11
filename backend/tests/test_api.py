
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "MiniShop API is running"
    }



from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "MiniShop API is running"
    }


def test_get_products():
    response = client.get("/products/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)



def test_get_existing_product():
    # First, fetch the available products
    response = client.get("/products/")
    assert response.status_code == 200

    products = response.json()

    # Skip this test's checks if the database has no products
    if not products:
        return

    product_id = products[0]["id"]

    # Fetch one product by its ID
    detail_response = client.get(f"/products/{product_id}")

    assert detail_response.status_code == 200
    assert detail_response.json()["id"] == product_id

def test_get_missing_product():
    response = client.get("/products/999999999")

    assert response.status_code == 404
