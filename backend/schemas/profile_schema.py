from pydantic import BaseModel, EmailStr, field_validator

from typing import Optional
from schemas.identifiers import normalize_numeric_identifier

class ProfileSchema(BaseModel):
        email: Optional[EmailStr] = None
        nama_lengkap: Optional[str] = None
        nik: Optional[str] = None
        nip: Optional[str] = None
        no_hp: Optional[str] = None
        alamat: Optional[str] = None
        role: Optional[str] = None
        instansi: Optional[str] = None
        alamat_instansi: Optional[str] = None
        nama_kepala_dinas: Optional[str] = None
        nip_kepala_dinas: Optional[str] = None
        wilayah_kerja: Optional[str] = None

        @field_validator("nik", "nip", "nip_kepala_dinas", mode="before")
        @classmethod
        def normalize_identifiers(cls, value):
                return normalize_numeric_identifier(value)
                
                