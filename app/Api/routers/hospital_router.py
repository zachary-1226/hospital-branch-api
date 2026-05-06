from fastapi import APIRouter, Depends, HTTPException
from app.Api.schemas.hospital_schema import HospitalCreate, HospitalResponse
from app.Application.services.hospital_service import HospitalService
from app.Core.exceptions import HospitalNotFoundError
from app.Api.dependencies.deps import get_hospital_service

router = APIRouter(prefix="/hospitals", tags=["hospitals"])

@router.post("/", response_model=HospitalResponse)
async def create_hospital(hospital: HospitalCreate, service: HospitalService = Depends(get_hospital_service)):
    try:
        result = service.create_hospital(hospital.name, hospital.address)
        return HospitalResponse(id=result.id, name=result.name, address=result.address)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{hospital_id}", response_model=HospitalResponse)
async def get_hospital(hospital_id: int, service: HospitalService = Depends(get_hospital_service)):
    try:
        result = service.get_hospital(hospital_id)
        return HospitalResponse(id=result.id, name=result.name, address=result.address)
    except HospitalNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))