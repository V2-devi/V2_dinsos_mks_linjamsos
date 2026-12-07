from pydantic import BaseModel, field_validator
from typing import Optional, List
from schemas.identifiers import normalize_numeric_identifier

class PPKS(BaseModel):
    nama_lengkap: str
    nik: Optional[str] = None
    kategori_ppks: str
    lokasi_penemuan: str
    tanggal_penemuan: str
    status_penanganan: str
    kecamatan: Optional[str] = None
    kelurahan: Optional[str] = None

    catatan_verifikator: Optional[str] = None

    bukti_foto_ppks: Optional[List[str]] = []

    @field_validator("nik", mode="before")
    @classmethod
    def normalize_nik(cls, value):
        return normalize_numeric_identifier(value)