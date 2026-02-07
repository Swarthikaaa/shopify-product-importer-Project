import os

# You can hardcode for dev store (allowed by assignment)
SHOPIFY_STORE = os.getenv("SHOPIFY_STORE", "your-store-name")
SHOPIFY_ACCESS_TOKEN = os.getenv("SHOPIFY_ACCESS_TOKEN", "your-access-token")

SHOPIFY_API_VERSION = "2023-10"

BASE_SHOPIFY_URL = (
    f"https://{SHOPIFY_STORE}.myshopify.com/admin/api/{SHOPIFY_API_VERSION}"
)
