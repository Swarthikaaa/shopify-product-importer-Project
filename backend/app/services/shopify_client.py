import os
import time
import requests
from typing import Optional
from dotenv import load_dotenv

# ---------------- ENV ---------------- #
load_dotenv()
SHOPIFY_STORE_URL = os.getenv("SHOPIFY_STORE_URL")
SHOPIFY_ACCESS_TOKEN = os.getenv("SHOPIFY_ACCESS_TOKEN")

if not SHOPIFY_STORE_URL or not SHOPIFY_ACCESS_TOKEN:
    raise RuntimeError("SHOPIFY_STORE_URL or SHOPIFY_ACCESS_TOKEN not set")

API_VERSION = "2026-01"
BASE_URL = f"https://{SHOPIFY_STORE_URL}/admin/api/{API_VERSION}"

HEADERS = {
    "X-Shopify-Access-Token": SHOPIFY_ACCESS_TOKEN,
    "Content-Type": "application/json",
}

# ---------------- REQUEST HELPER ---------------- #
def _request(method: str, url: str, payload: Optional[dict] = None):
    response = requests.request(method, url, headers=HEADERS, json=payload, timeout=30)
    if response.status_code == 429:
        time.sleep(1)
        return _request(method, url, payload)
    if not response.ok:
        raise RuntimeError(f"Shopify API error {response.status_code}: {response.text}")
    return response.json()

# ---------------- PRODUCT ---------------- #
def get_product_by_handle(handle: str):
    url = f"{BASE_URL}/products.json?handle={handle}"
    data = _request("GET", url)
    products = data.get("products", [])
    return products[0] if products else None

def create_product(payload: dict):
    data = _request("POST", f"{BASE_URL}/products.json", {"product": payload})
    return data["product"]

def update_product(product_id: int, payload: dict):
    merge_payload = {"id": product_id, **payload}
    data = _request("PUT", f"{BASE_URL}/products/{product_id}.json", {"product": merge_payload})
    return data["product"]

# ---------------- VARIANTS ---------------- #
def get_variants_for_product(product_id: int):
    data = _request("GET", f"{BASE_URL}/products/{product_id}/variants.json")
    return data.get("variants", [])

def find_variant(product_id: int, variant_id: Optional[int] = None, sku: Optional[str] = None):
    variants = get_variants_for_product(product_id)
    if variant_id:
        for v in variants:
            if v["id"] == variant_id:
                return v
    if sku:
        matches = [v for v in variants if v.get("sku") == sku]
        if len(matches) > 1:
            raise RuntimeError(f"SKU collision detected: {sku}")
        return matches[0] if matches else None
    return None

def create_variant(product_id: int, payload: dict):
    # Ensure money fields are strings
    if "price" in payload and payload["price"] is not None:
        payload["price"] = str(payload["price"])
    if "compare_at_price" in payload and payload["compare_at_price"] is not None:
        payload["compare_at_price"] = str(payload["compare_at_price"])

    data = _request("POST", f"{BASE_URL}/products/{product_id}/variants.json", {"variant": payload})
    return data["variant"]

def update_variant(product_id: int, variant_id: int, payload: dict):
    if "price" in payload and payload["price"] is not None:
        payload["price"] = str(payload["price"])
    if "compare_at_price" in payload and payload["compare_at_price"] is not None:
        payload["compare_at_price"] = str(payload["compare_at_price"])
    merge_payload = {"id": variant_id, **payload}
    data = _request("PUT", f"{BASE_URL}/products/{product_id}/variants/{variant_id}.json", {"variant": merge_payload})
    return data["variant"]

def create_or_update_variant(product_id: int, payload: dict):
    existing = find_variant(product_id, sku=payload.get("sku"), variant_id=payload.get("id"))
    if existing:
        return update_variant(product_id, existing["id"], payload)
    return create_variant(product_id, payload)