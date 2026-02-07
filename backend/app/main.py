from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.import_products import router as import_router

app = FastAPI(title="Shopify Product Import Engine")

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(import_router, prefix="/import", tags=["Import"])

@app.get("/")
def root():
    return {"status": "Backend is running"}
