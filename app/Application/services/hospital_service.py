from app.Domain.models.hospital import Hospital
from app.Application.Instances.hospital_instance import HospitalRepository
from app.Core.exceptions import HospitalNotFoundError

class HospitalService:
    def __init__(self, repository: HospitalRepository):
        self.repository = repository

    def create_hospital(self, name: str, address: str) -> Hospital:
        hospital = Hospital(id=0, name=name, address=address)
        return self.repository.add(hospital)

    def get_hospital(self, hospital_id: int) -> Hospital:
        hospital = self.repository.get_by_id(hospital_id)
        if not hospital:
            raise HospitalNotFoundError(f"Hospital with id {hospital_id} not found")
        return hospital