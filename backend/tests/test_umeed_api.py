import os

import pytest
import requests


# Core Project Umeed public API endpoint coverage
BASE_URL = os.environ.get("REACT_APP_BACKEND_URL")


@pytest.fixture(scope="session")
def api_base_url():
    if not BASE_URL:
        pytest.skip("REACT_APP_BACKEND_URL is not set")
    return BASE_URL.rstrip("/")


@pytest.fixture(scope="session")
def api_client():
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json"})
    return session


def test_categories_endpoint(api_client, api_base_url):
    response = api_client.get(f"{api_base_url}/api/categories", timeout=20)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 4
    first = data[0]
    assert first["slug"]
    assert first["name"]


def test_products_endpoint(api_client, api_base_url):
    response = api_client.get(f"{api_base_url}/api/products", timeout=20)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    product = data[0]
    assert product["slug"]
    assert isinstance(product["price"], int)


def test_product_detail_by_slug(api_client, api_base_url):
    response = api_client.get(f"{api_base_url}/api/products/umeed-craft", timeout=20)
    assert response.status_code == 200
    data = response.json()
    assert data["slug"] == "umeed-craft"
    assert data["name"]


def test_contact_config(api_client, api_base_url):
    response = api_client.get(f"{api_base_url}/api/contact-config", timeout=20)
    assert response.status_code == 200
    data = response.json()
    assert "whatsapp_number" in data
    assert "instagram_handle" in data
    assert "email" in data


def test_impact(api_client, api_base_url):
    response = api_client.get(f"{api_base_url}/api/impact", timeout=20)
    assert response.status_code == 200
    data = response.json()
    assert "headline" in data
    assert "metrics" in data
    assert isinstance(data["metrics"], list)


def test_create_order_and_validate_response(api_client, api_base_url):
    payload = {
        "customer_name": "TEST QA User",
        "email": "test.qa@example.com",
        "phone": "+919999999999",
        "city": "Ahmedabad",
        "items": [
            {
                "slug": "umeed-heritage-tote",
                "name": "The Umeed Heritage Tote",
                "price": 1850,
                "quantity": 1,
            }
        ],
        "message": "TEST order submission",
    }
    response = api_client.post(f"{api_base_url}/api/orders", json=payload, timeout=20)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "whatsapp_confirmation_pending"
    assert data["total"] == 1850
    assert data["item_count"] == 1
    assert "Project Umeed order request" in data["whatsapp_message"]


def test_create_order_empty_cart_validation(api_client, api_base_url):
    payload = {
        "customer_name": "TEST QA User",
        "email": "test.qa@example.com",
        "phone": "+919999999999",
        "city": "Ahmedabad",
        "items": [],
        "message": "TEST empty cart",
    }
    response = api_client.post(f"{api_base_url}/api/orders", json=payload, timeout=20)
    assert response.status_code == 400
    data = response.json()
    assert data["detail"] == "Cart is empty"


def test_create_inquiry_and_validate_response(api_client, api_base_url):
    payload = {
        "inquiry_type": "gifting",
        "name": "TEST Gifting Lead",
        "email": "gifting.test@example.com",
        "phone": "+918888888888",
        "organization": "TEST Org",
        "message": "Need 100 tote bags for event",
    }
    response = api_client.post(f"{api_base_url}/api/inquiries", json=payload, timeout=20)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "received"
    assert data["inquiry_type"] == "gifting"
    assert data["id"]
