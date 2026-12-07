from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime
from schemas.identifiers import normalize_numeric_identifier

# =========================================
# CREATE ANGGOTA
# =========================================
class Anggota(BaseModel):

    nik: Optional[str] = None

    nama_anggota_keluarga: Optional[str] = None

    hubungan_keluarga: Optional[str] = None

    jenis_kelamin: Optional[str] = None

    tanggal_lahir: Optional[str] = None

    status_keadaan: Optional[str] = None

    kondisi_khusus: Optional[str] = None

    surat_kematian: Optional[str] = None

    @field_validator("nik", mode="before")
    @classmethod
    def normalize_nik(cls, value):
        return normalize_numeric_identifier(value)

# =========================================
# UPDATE KONDISI KHUSUS
# =========================================

class UpdateKondisiKhusus(BaseModel):

    nik: Optional[str] = None

    nama_anggota_keluarga: Optional[str] = None

    hubungan_keluarga: Optional[str] = None

    jenis_kelamin: Optional[str] = None

    tanggal_lahir: Optional[str] = None

    status_keadaan: Optional[str] = None

    kondisi_khusus: Optional[str] = None

    surat_kematian: Optional[str] = None

    @field_validator("nik", mode="before")
    @classmethod
    def normalize_nik(cls, value):
        return normalize_numeric_identifier(value)

   