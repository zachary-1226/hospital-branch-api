from pydantic import BaseModel

class HospitalCreate(BaseModel):
    name: str
    address: str

class HospitalResponse(BaseModel):
    id: int
    name: str
    address: str