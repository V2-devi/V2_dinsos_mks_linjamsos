from fastapi import APIRouter, HTTPException
from services.bansos_service import (
    get_pengusulan_service,
    approve_pengusulan_service,
    reject_pengusulan_service,
    create_pengusulan
)
from schemas.bansos_schema import PengusulanCreate

router = APIRouter(prefix="/bansos", tags=["Bansos"])

@router.post("/pengusulan")
def create(data: PengusulanCreate):
    try:
        return create_pengusulan(data)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@router.get("/pengusulan")
def get_pengusulan():
    return get_pengusulan_service()

@router.put("/pengusulan/{id}/approve")
def approve_pengusulan(id: str):
    try:
        return approve_pengusulan_service(id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@router.put("/pengusulan/{id}/reject")
def reject_pengusulan(id: str):
    try:
        return reject_pengusulan_service(id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))



