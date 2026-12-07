from pydantic import BaseModel, field_validator
from datetime import datetime
from typing import Optional
from schemas.identifiers import normalize_numeric_identifier

class PengusulanCreate(BaseModel):
    id: Optional[int] = None
    no_kk: int 
    tanggal_usulan: datetime
    catatan_verifikator_bansos: Optional[str] = None
    alamat: str
    kecamatan: str
    kelurahan: str
    nik: str
    status_pengusulan: str

    nama_kepala_keluarga: str   
    jenis_bansos: str

    @field_validator("nik", mode="before")
    @classmethod
    def normalize_nik(cls, value):
        return normalize_numeric_identifier(value)
  