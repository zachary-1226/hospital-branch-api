from typing import List
from app.Domain.models.branch import Branch
from app.Application.Instances.branch_instance import BranchRepository
from app.Application.Instances.hospital_instance import HospitalRepository
from app.Core.exceptions import HospitalNotFoundError

class BranchService:
    def __init__(self, branch_repository: BranchRepository, hospital_repository: HospitalRepository):
        self.branch_repository = branch_repository
        self.hospital_repository = hospital_repository

    def create_branch(self, name: str, hospital_id: int, location: str) -> Branch:
       
        hospital = self.hospital_repository.get_by_id(hospital_id)
        if not hospital:
            raise HospitalNotFoundError(f"Hospital with id {hospital_id} not found")
        branch = Branch(id=None, name=name, hospital_id=hospital_id, location=location)
        return self.branch_repository.add(branch)

    def get_hospital_branches(self, hospital_id: int) -> List[Branch]:
        return self.branch_repository.get_by_hospital_id(hospital_id)  

    def get_branch(self, branch_id: int) -> Branch:
        branch = self.branch_repository.get_by_id(branch_id)
        if not branch:
            raise HospitalNotFoundError(f"Branch with id {branch_id} not found")
        return branch