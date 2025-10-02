# app/main.py
from fastapi import FastAPI
from app.adapters.inmemory_repository import InMemoryPatientRepository
from app.adapters.audit_logger import AuditLogger
from app.services.patient_service import PatientService
from app.api import patients as patients_api

def create_app():
    app = FastAPI(title="MediTrack (clean-arch demo)")

    # Instancias concretas (singletons para demo)
    repo = InMemoryPatientRepository()
    auditor = AuditLogger()
    service = PatientService(repo=repo, auditor=auditor)

    # Sobrescribimos la dependencia del router para devolver la instancia concreta
    app.dependency_overrides[patients_api.get_patient_service] = lambda: service

    # Montamos el router
    app.include_router(patients_api.router)

    # Endpoint simple para ver logs de auditoría
    @app.get("/audit")
    def get_audit():
        return auditor.events

    # Root
    @app.get("/")
    def root():
        return {"service": "MediTrack demo", "version": "1.0"}

    return app

app = create_app()