from pydantic import BaseModel, field_validator
from datetime import datetime
from typing import Optional
from schemas.identifiers import normalize_numeric_identifier

class Keluarga(BaseModel):
  no_kk: int
  alamat: str
  nama_kepala_keluarga: str
  kelurahan: str
  kecamatan: str
  jenis_kelamin: str
  tanggal_lahir: str
  nik: Optional[str] = None
  updated_at: Optional[datetime] = None

  @field_validator("nik", mode="before")
  @classmethod
  def normalize_nik(cls, value):
    return normalize_numeric_identifier(value)

  hasil_desil: Optional[str] = None
  skor_pmt: Optional[float] = None
  tanggal_hitung_desil: Optional[datetime] = None
  

  kategori_desil: Optional[str] = None
  tanggal_terakhir_update: Optional[str] = None


class UpdateDesil(BaseModel):

    skor_pmt: Optional[float] = None
    hasil_desil: Optional[str] = None
    kategori_desil: Optional[str] = None
    tanggal_hitung_desil: Optional[str] = None
    tanggal_terakhir_update: Optional[str] = None
 
 
 