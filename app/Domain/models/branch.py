from dataclasses import dataclass

@dataclass
class Branch:
    id: int
    name: str
    hospital_id: int
    location: str