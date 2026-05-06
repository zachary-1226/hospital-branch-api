from fastapi import Depends
from sqlalchemy.orm import Session
from app.Application.services.hospital_service import HospitalService
from app.Application.services.branch_service import BranchService
from app.Infrastructure.repositories.hospital_repository_impl import HospitalRepositoryImpl
from app.Infrastructure.repositories.branch_repository_impl import BranchRepositoryImpl
from app.Infrastructure.db.session import get_db_session

def get_db():
    db = next(get_db_session())
    try:
        yield db
    finally:
        db.close()

def get_hospital_service(db: Session = Depends(get_db)):
    hospital_repo = HospitalRepositoryImpl(db)  # Instantiate the implementation
    return HospitalService(hospital_repo)

def get_branch_service(db: Session = Depends(get_db)):
    hospital_repo = HospitalRepositoryImpl(db)
    branch_repo = BranchRepositoryImpl(db)
    return BranchService(branch_repo, hospital_repo)