from fastapi import APIRouter, UploadFile, File, HTTPException
import pandas as pd
from app.services.shopify_client import (
    get_product_by_handle,
    create_product,
    update_product,
    create_or_update_variant,
)

router = APIRouter(prefix="", tags=["Import"])

@router.post("/products")
async def import_products(file: UploadFile = File(...)):
    if not file.filename.lower().endswith((".csv", ".xlsx", ".xls")):
        raise HTTPException(status_code=400, detail="Only CSV/Excel files are supported")

    # ---------------- PARSE ---------------- #
    try:
        if file.filename.endswith(".csv"):
            df = pd.read_csv(file.file)
        else:
            df = pd.read_excel(file.file)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to parse file: {str(e)}")

    df.fillna("", inplace=True)  # Replace NaN with empty string

    products_map = {}
    errors = []

    for _, row in df.iterrows():
        handle = row.get("Handle")
        title = row.get("Title")
        key = handle or title
        if not key:
            errors.append("Missing Handle and Title")
            continue

        if key not in products_map:
            products_map[key] = {
                "product": {
                    "handle": handle or None,
                    "title": title or None,
                    "body_html": row.get("Body (HTML)") or None,
                    "vendor": row.get("Vendor") or None,
                    "product_type": row.get("Product Type") or None,
                    "tags": row.get("Tags") or None,
                },
                "variants": [],
            }

        # ---------------- VARIANT ---------------- #
        variant = {"sku": row.get("Variant SKU") or None}

        # Price as string
        price = row.get("Variant Price")
        if price not in ("", None):
            variant["price"] = str(price)

        compare_at_price = row.get("Variant Compare At Price")
        if compare_at_price not in ("", None):
            variant["compare_at_price"] = str(compare_at_price)

        inventory = row.get("Variant Inventory Qty")
        try:
            if inventory not in ("", None):
                variant["inventory_quantity"] = int(inventory)
        except Exception:
            errors.append(f"Invalid inventory for SKU '{variant.get('sku')}'")

        option1 = row.get("Option1 Value")
        if option1:
            variant["option1"] = option1

        products_map[key]["variants"].append(variant)

    # ---------------- IMPORT TO SHOPIFY ---------------- #
    created = 0
    updated = 0
    variants_processed = 0

    for item in products_map.values():
        product_payload = {k: v for k, v in item["product"].items() if v not in (None, "")}

        existing_product = get_product_by_handle(product_payload.get("handle")) if product_payload.get("handle") else None

        if existing_product:
            product_id = existing_product["id"]
            update_product(product_id, product_payload)
            updated += 1
        else:
            created_product = create_product(product_payload)
            product_id = created_product["id"]
            created += 1

        for variant in item["variants"]:
            if not variant.get("sku"):
                errors.append(f"Variant missing SKU for product '{product_payload.get('handle')}'")
                continue
            try:
                create_or_update_variant(product_id, variant)
                variants_processed += 1
            except Exception as e:
                errors.append(f"Variant error for SKU '{variant.get('sku')}' in product '{product_payload.get('handle')}': {str(e)}")

    return {
        "created": created,
        "updated": updated,
        "variants": variants_processed,
        "errors": errors,
    }