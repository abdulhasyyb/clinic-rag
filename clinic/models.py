from dataclasses import dataclass


@dataclass
class User:
    id: int
    tenant_id: int
    role: str

@dataclass
class Note:
    id: int
    tenant_id: int
    patient_id: int
    body: str
