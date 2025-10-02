# app/services/patient_service.py
from typing import List, Optional
from app.domain.models import Patient, PatientCreate
from app.ports.patient_repository import PatientRepository
from app.adapters.audit_logger import AuditLogger
import uuid
from datetime import datetime

class PatientService:
    def __init__(self, repo: PatientRepository, auditor: AuditLogger):
        self.repo = repo
        self.auditor = auditor

    def create_patient(self, data: PatientCreate, actor: str = "system") -> Patient:
        new_id = str(uuid.uuid4())
        now = datetime.utcnow().isoformat() + "Z"
        patient = Patient(
            id=new_id,
            first_name=data.first_name,
            last_name=data.last_name,
            email=data.email,
            date_of_birth=data.date_of_birth,
            created_at=now
        )
        self.repo.add(patient)
        self.auditor.log(actor, "create_patient", f"patient:{new_id}", patient.dict())
        return patient

    def list_patients(self, actor: str = "system") -> List[Patient]:
        patients = self.repo.list_all()
        self.auditor.log(actor, "list_patients", "patients", {"count": len(patients)})
        return patients

    def get_patient(self, patient_id: str, actor: str = "system") -> Optional[Patient]:
        p = self.repo.get(patient_id)
        self.auditor.log(actor, "get_patient", f"patient:{patient_id}", {"found": bool(p)})
        return p

    def update_email(self, patient_id: str, new_email: str, actor: str = "system") -> Patient:
        patient = self.repo.get(patient_id)
        if not patient:
            raise KeyError("Patient not found")
        old = patient.email
        patient.email = new_email
        self.repo.update(patient)
        self.auditor.log(actor, "update_patient_email", f"patient:{patient_id}", {"old": old, "new": new_email})
        return patient

    def delete_patient(self, patient_id: str, actor: str = "system"):
        deleted = self.repo.delete(patient_id)
        if not deleted:
            raise KeyError("Patient not found")
        self.auditor.log(actor, "delete_patient", f"patient:{patient_id}", {})
        return deleted
