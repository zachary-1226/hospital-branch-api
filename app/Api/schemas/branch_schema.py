from pydantic import BaseModel

class BranchCreate(BaseModel):
    name: str
    hospital_id: int
    location: str

class BranchResponse(BaseModel):
    id: int
    name: str
    hospital_id: int
    location: str