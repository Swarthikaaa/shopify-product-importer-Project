# Standalone Shopify Product Import Engine (Matrixify-Lite)

## Overview
This project is a standalone Shopify product import module that allows you to import products and variants from CSV or Excel files into a Shopify store. It focuses on **MERGE update behavior**, ensuring existing products and variants are updated only for fields present in the import, while creating new ones if they do not exist.

The app runs locally and can interact with a Shopify development store using API credentials stored in `.env`.

---

## Tech Stack

- **Backend:** Python, FastAPI  
- **Frontend:** React, Vite  
- **Database (optional):** Supabase (Postgres + Auth)  
- **Task queue (optional):** Celery for large jobs  

---

## Features

### Backend

- Accepts CSV or Excel files following Shopify/Matrixify import template.  
- Supports **product-level fields**:
  - ID (optional)  
  - Handle  
  - Title  
  - Body (HTML) / Description  
  - Vendor  
  - Product Type  
  - Tags (comma-separated)  
- Supports **variant-level fields**:
  - Variant SKU  
  - Variant Price  
  - Variant Compare At Price  
  - Variant Inventory Qty  
  - Option1 Name & Option1 Value  
  - Variant Weight  
- Multi-row product definitions (one row per variant) supported.  
- MERGE behavior for updates:
  - Only updates fields present in import  
  - Creates new products/variants if they do not exist  
- Variant identification:
  - Primary key: Variant ID (optional)  
  - Fallback: Variant SKU (unique within store)  
- Shopify API integration via REST API with hardcoded or `.env` credentials  
- Error handling and logging for failed rows or invalid data  

### Frontend

- Minimal, modern UI using React + Vite  
- File upload (CSV/Excel) with preview table (first 10 rows)  
- Trigger backend import with real-time progress  
- Display import summary:
  - Products created  
  - Products updated  
  - Variants processed  
  - Errors  

---

## Setup Instructions

### Prerequisites

- Python 3.10+  
- Node.js 18+  
- Shopify development store (with Admin API credentials)  

### Backend Setup

1. Navigate to the backend folder:  
   ```bash
   cd backend
Install dependencies:
pip install -r requirements.txt

Create a .env file with your Shopify credentials:
SHOPIFY_STORE_URL=<your-store>.myshopify.com
SHOPIFY_ACCESS_TOKEN=<your-access-token>

Run the FastAPI server:

uvicorn app.main:app --reload
Backend API available at:
http://127.0.0.1:8000

Frontend Setup
Navigate to the frontend folder:
cd frontend
Install dependencies:
npm install
Run the frontend:
npm run dev

Open browser at:
http://localhost:5173

API Endpoints
POST /import/products
Upload CSV or Excel file to import products and variants.
Request: Multipart file upload (CSV/Excel)
Response:

{
  "created": 1,
  "updated": 2,
  "variants": 3,
  "errors": [
    "Variant error for SKU 'TS-BASIC-S' in product 'shirt-basic': Invalid inventory"
  ]
}

Example CSV Import Template
Handle,Title,Body (HTML),Vendor,Product Type,Tags,Variant SKU,Variant Price,Variant Inventory Qty,Option1 Name,Option1 Value
shirt-basic,Basic Tee,Classic t-shirt,Acme,Shirts,"basic,tee",TS-BASIC-S,19.99,50,Size,S
shirt-basic,Basic Tee,,,,"",TS-BASIC-M,19.99,60,Size,M
shirt-basic,Basic Tee,,,,"",TS-BASIC-L,19.99,40,Size,L