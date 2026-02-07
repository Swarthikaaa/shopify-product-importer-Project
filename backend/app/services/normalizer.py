import pandas as pd

def normalize_products(df: pd.DataFrame):
    """
    Converts a DataFrame from the CSV into a list of product dictionaries suitable for Shopify import.
    Handles multiple variants per product.
    """
    products = {}

    for _, row in df.iterrows():
        handle = row.get("Handle")
        if not handle:
            continue

        # Initialize product if first time seeing this handle
        if handle not in products:
            products[handle] = {
                "handle": handle,
                "title": row.get("Title"),
                "body_html": row.get("Body (HTML)"),
                "vendor": row.get("Vendor"),
                "product_type": row.get("Product Type"),
                "tags": row.get("Tags"),
                "variants": []
            }

        # Prepare variant
        variant = {
            "sku": row.get("Variant SKU"),
            "price": row.get("Variant Price"),
            "inventory_qty": row.get("Variant Inventory Qty"),
        }

        # Map options if present
        option1_name = row.get("Option1 Name")
        option1_value = row.get("Option1 Value")
        if option1_name and option1_value:
            variant["option1_name"] = option1_name
            variant["option1_value"] = option1_value

        products[handle]["variants"].append(variant)

    return list(products.values())
