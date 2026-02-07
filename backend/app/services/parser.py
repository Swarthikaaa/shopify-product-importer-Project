import pandas as pd
from fastapi import UploadFile
import math

def read_import_file(file: UploadFile) -> pd.DataFrame:
    """Reads CSV or Excel file into DataFrame."""
    filename = file.filename.lower()
    if filename.endswith(".csv"):
        df = pd.read_csv(file.file)
    elif filename.endswith((".xlsx", ".xls")):
        df = pd.read_excel(file.file)
    else:
        raise ValueError("Unsupported file format. Upload CSV or Excel.")
    return df


def normalize_products(df: pd.DataFrame):
    """Groups rows into product dicts with variants, merge-safe, NaN-safe."""
    products = {}

    for _, row in df.iterrows():
        handle = str(row.get("Handle") or "").strip()
        if not handle:
            continue

        if handle not in products:
            products[handle] = {
                "handle": handle,
                "title": row.get("Title") or handle,
                "body_html": row.get("Body (HTML)"),
                "vendor": row.get("Vendor"),
                "product_type": row.get("Product Type"),
                "tags": row.get("Tags"),
                "variants": []
            }

        # Variant parsing with safe numeric conversion
        def safe_float(value):
            try:
                if value is None or (isinstance(value, float) and math.isnan(value)):
                    return None
                return str(float(value))
            except:
                return None

        def safe_int(value):
            try:
                if value is None or (isinstance(value, float) and math.isnan(value)):
                    return None
                return int(value)
            except:
                return None

        variant = {
            "sku": str(row.get("Variant SKU") or "").strip(),
            "price": safe_float(row.get("Variant Price")),
            "compare_at_price": safe_float(row.get("Variant Compare At Price")),
            "inventory_quantity": safe_int(row.get("Variant Inventory Qty")),
            "option1": row.get("Option1 Value") or None,
            "option2": row.get("Option2 Value") or None,
            "option3": row.get("Option3 Value") or None,
        }

        products[handle]["variants"].append(variant)

    return list(products.values())
