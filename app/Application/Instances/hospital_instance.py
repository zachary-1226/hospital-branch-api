from abc import ABC, abstractmethod
from typing import List
from app.Domain.models.hospital import Hospital

class HospitalRepository(ABC):
    @abstractmethod
    def add(self, hospital: Hospital) -> Hospital:
        pass

    @abstractmethod
    def get_by_id(self, hospital_id: int) -> Hospital:
        pass

    @abstractmethod
    def get_all(self) -> List[Hospital]:
        pass