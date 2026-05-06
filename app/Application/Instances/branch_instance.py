from abc import ABC, abstractmethod
from typing import List
from app.Domain.models.branch import Branch

class BranchRepository(ABC):
    @abstractmethod
    def add(self, branch: Branch) -> Branch:
        pass

    @abstractmethod
    def get_by_id(self, branch_id: int) -> Branch:
        pass

    @abstractmethod
    def get_by_hospital_id(self, hospital_id: int) -> List[Branch]:
        pass