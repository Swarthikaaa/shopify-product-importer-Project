import os
from dotenv import load_dotenv

# Load .env
load_dotenv()

# Print values
print("SHOPIFY_STORE_URL:", os.getenv("SHOPIFY_STORE_URL"))
print("SHOPIFY_API_TOKEN:", os.getenv("SHOPIFY_API_TOKEN"))
