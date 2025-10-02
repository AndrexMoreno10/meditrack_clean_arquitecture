# app/domain/models.py
from pydantic import BaseModel, EmailStr
from typing import Optional

class Patient(BaseModel):
    id: str
    first_name: str
    last_name: str
    email: EmailStr
    date_of_birth: str
    created_at: str

class PatientCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    date_of_birth: str