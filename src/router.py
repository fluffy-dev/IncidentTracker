from fastapi import APIRouter
from src.incidents.router import router as incident_router

router = APIRouter(prefix="/v1", tags=["v1"])

#register router of another apps

router.include_router(incident_router)
