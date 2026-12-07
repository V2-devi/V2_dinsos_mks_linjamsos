from typing import Optional
from pydantic import BaseModel, EmailStr, field_validator
from schemas.identifiers import normalize_numeric_identifier


class RegisterSchema(BaseModel):
    email: EmailStr
    password: str
    nama_lengkap: Optional[str] = None
    nik: Optional[str] = None
    nip: Optional[str] = None
    role: Optional[str] = None
    no_hp: Optional[str] = None
    alamat: Optional[str] = None
    wilayah_kerja: Optional[str] = None

    @field_validator("nik", "nip", mode="before")
    @classmethod
    def normalize_identifiers(cls, value):
        return normalize_numeric_identifier(value)


class LoginSchema(BaseModel):
    email: EmailStr
    password: str

