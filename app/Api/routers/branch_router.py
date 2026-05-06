from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.Api.schemas.branch_schema import BranchCreate, BranchResponse
from app.Application.services.branch_service import BranchService
from app.Core.exceptions import BranchNotFoundError, HospitalNotFoundError
from app.Api.dependencies.deps import get_branch_service

router = APIRouter(prefix="/branches", tags=["Branches"])

@router.post("/", response_model=BranchResponse)
async def create_branch(branch: BranchCreate, service: BranchService = Depends(get_branch_service)):
    try:
        result = service.create_branch(branch.name, branch.hospital_id, branch.location)
        return BranchResponse(id=result.id, name=result.name, hospital_id=result.hospital_id, location=result.location)
    except (ValueError, HospitalNotFoundError) as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{branch_id}", response_model=BranchResponse)
async def get_branch(branch_id: int, service: BranchService = Depends(get_branch_service)):
    try:
        result = service.get_branch(branch_id)
        return BranchResponse(id=result.id, name=result.name, hospital_id=result.hospital_id, location=result.location)
    except BranchNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    
@router.get("/", response_model=List[BranchResponse])
async def get_hospital_branches(hospital_id: int, service: BranchService = Depends(get_branch_service)):
    try:
        results = service.get_hospital_branches(hospital_id)
        return [BranchResponse(id=r.id, name=r.name, hospital_id=r.hospital_id, location=r.location) for r in results]
    except HospitalNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))