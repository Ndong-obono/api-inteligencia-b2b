from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, HttpUrl
from app.core.extractor import extraer_datos_producto

router = APIRouter()

class PeticionExtraccion(BaseModel):
    url: HttpUrl

@router.post("/extraer-precio")
async def endpoint_extraer_precio(peticion: PeticionExtraccion):   # ← async
    url_objetivo = str(peticion.url)
    try:
        datos = await extraer_datos_producto(url_objetivo)         # ← await
        return {"status": "success", "data": datos}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))