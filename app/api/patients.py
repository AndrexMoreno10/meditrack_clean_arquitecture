# app/api/patients.py
from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.domain.models import Patient, PatientCreate
from app.services.patient_service import PatientService

router = APIRouter(prefix="/patients", tags=["patients"])

# Esta dependencia será sobrescrita en main.py para inyectar la instancia concreta
def get_patient_service() -> PatientService:
    raise RuntimeError("Dependency not provided")

@router.post("/", response_model=Patient)
def create_patient(payload: PatientCreate, service: PatientService = Depends(get_patient_service)):
    return service.create_patient(payload, actor="admin")

@router.get("/", response_model=List[Patient])
def list_patients(service: PatientService = Depends(get_patient_service)):
    return service.list_patients(actor="admin")

@router.get("/{patient_id}", response_model=Patient)
def get_patient(patient_id: str, service: PatientService = Depends(get_patient_service)):
    p = service.get_patient(patient_id, actor="doctor")
    if not p:
        raise HTTPException(status_code=404, detail="Patient not found")
    return p

@router.put("/{patient_id}/email", response_model=Patient)
def update_email(patient_id: str, new_email: str, service: PatientService = Depends(get_patient_service)):
    try:
        return service.update_email(patient_id, new_email, actor="doctor")
    except KeyError:
        raise HTTPException(status_code=404, detail="Patient not found")

@router.delete("/{patient_id}")
def delete_patient(patient_id: str, service: PatientService = Depends(get_patient_service)):
    try:
        service.delete_patient(patient_id, actor="admin")
        return {"status": "deleted"}
    except KeyError:
        raise HTTPException(status_code=404, detail="Patient not found")