from typing import List
from sqlalchemy.orm import Session
from app.Domain.models.branch import Branch
from app.Application.Instances.branch_instance import BranchRepository
from app.Infrastructure.db.models import Branch as BranchModel
from app.Core.exceptions import BranchNotFoundError

class BranchRepositoryImpl(BranchRepository):
    def __init__(self, session: Session):
        self.session = session

    def add(self, branch: Branch) -> Branch:
        db_branch = BranchModel(name=branch.name, hospital_id=branch.hospital_id, location=branch.location)
        self.session.add(db_branch)
        self.session.flush()
        print(f"Committing branch with ID: {db_branch.id}")  # Debug
        self.session.commit()
        branch.id = db_branch.id
        print(f"Committed branch with ID: {branch.id}")  # Confirm
        return branch

    def get_by_id(self, branch_id: int) -> Branch:
        db_branch = self.session.query(BranchModel).filter_by(id=branch_id).first()
        if not db_branch:
            raise BranchNotFoundError(f"Branch with id {branch_id} not found")
        return Branch(id=db_branch.id, name=db_branch.name, hospital_id=db_branch.hospital_id, location=db_branch.location)

    def get_by_hospital_id(self, hospital_id: int) -> List[Branch]:
        db_branches = self.session.query(BranchModel).filter_by(hospital_id=hospital_id).all()
        return [Branch(id=b.id, name=b.name, hospital_id=b.hospital_id, location=b.location) for b in db_branches]