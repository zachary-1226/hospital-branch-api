from typing import List
from sqlalchemy.orm import Session
from app.Domain.models.hospital import Hospital
from app.Application.Instances.hospital_instance import HospitalRepository
from app.Infrastructure.db.models import Hospital as HospitalModel
from app.Core.exceptions import HospitalNotFoundError

class HospitalRepositoryImpl(HospitalRepository):
      def __init__(self, session: Session):
          self.session = session

      def add(self, hospital: Hospital) -> Hospital:
          db_hospital = HospitalModel(name=hospital.name, address=hospital.address)
          self.session.add(db_hospital)
          self.session.flush()  # Assigns ID
          print(f"Committing hospital with ID: {db_hospital.id}")  # Debug output
          self.session.commit()  # Persist to database
          hospital.id = db_hospital.id
          print(f"Committed hospital with ID: {hospital.id}")  # Confirm commit
          return hospital

      def get_by_id(self, hospital_id: int) -> Hospital:
          db_hospital = self.session.query(HospitalModel).filter_by(id=hospital_id).first()
          if not db_hospital:
              raise HospitalNotFoundError(f"Hospital with id {hospital_id} not found")
          return Hospital(id=db_hospital.id, name=db_hospital.name, address=db_hospital.address)

      def get_all(self) -> List[Hospital]:
          db_hospitals = self.session.query(HospitalModel).all()
          return [Hospital(id=h.id, name=h.name, address=h.address) for h in db_hospitals]