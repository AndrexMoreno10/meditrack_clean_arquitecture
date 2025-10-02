# app/adapters/inmemory_repository.py
from typing import Dict, List, Optional
from app.domain.models import Patient

class InMemoryPatientRepository:
    def __init__(self):
        self.storage: Dict[str, Patient] = {}

    def add(self, patient: Patient) -> None:
        self.storage[patient.id] = patient

    def get(self, patient_id: str) -> Optional[Patient]:
        return self.storage.get(patient_id)

    def update(self, patient: Patient) -> None:
        if patient.id not in self.storage:
            raise KeyError("Patient not found")
        self.storage[patient.id] = patient

    def delete(self, patient_id: str) -> Optional[Patient]:
        return self.storage.pop(patient_id, None)

    def list_all(self) -> List[Patient]:
        return list(self.storage.values())