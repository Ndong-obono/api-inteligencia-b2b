from fastapi import FastAPI
from fastapi.responses import JSONResponse
from app.api.scraper import router as scraper_router

app = FastAPI(
    title="Price Intelligence API",
    description="API de extracción de precios en tiempo real para B2B",
    version="1.0.0"
)

app.include_router(scraper_router, prefix="/api/v1")

@app.get("/")
def health_check():
    return JSONResponse(content={"status": "online", "message": "Motor de inteligencia activo."})