from config.database import supabase
from schemas.bansos_schema import PengusulanCreate

def create_pengusulan(data: PengusulanCreate):
    dtsen = supabase.table("keluarga") \
        .select("no_kk") \
        .eq("no_kk", str(data.no_kk)) \
        .limit(1) \
        .execute()

    if not dtsen.data:
        raise ValueError("Usulan bansos hanya dapat dibuat untuk KK yang sudah terdaftar di DTSEN.")

    result = supabase.table("pengusulan_bansos").insert({
        "no_kk": data.no_kk,
        "tanggal_usulan": data.tanggal_usulan,
        "catatan_verifikator_bansos": data.catatan_verifikator_bansos,
        "alamat": data.alamat,
        "kecamatan": data.kecamatan,
        "kelurahan": data.kelurahan,
        "nik": data.nik,
        "status_pengusulan": "Belum",
        "nama_kepala_keluarga": data.nama_kepala_keluarga,
        "jenis_bansos": data.jenis_bansos,
    }).execute()

    return result.data


def get_pengusulan_service():

    res = supabase.table("pengusulan_bansos") \
        .select("""
            id,
            no_kk,
            tanggal_usulan,
            status_pengusulan,
            catatan_verifikator_bansos,
            alamat,
            kecamatan,
            kelurahan,
            nik,
            nama_kepala_keluarga,
            jenis_bansos,
            keluarga (
                kecamatan,
                kelurahan,
                alamat
            )
        """) \
        .execute()
    

    data = []

    for item in res.data:
        data.append({
            "id": item["id"],
            "nama_kepala_keluarga": item.get("nama_kepala_keluarga") or item.get("nama_lengkap"),
            "nik": item.get("nik"),
            "no_kk": item.get("no_kk"),
            "tanggal_usulan": item["tanggal_usulan"],
            "status_pengusulan": item["status_pengusulan"],
            "jenis_bansos": item["jenis_bansos"],
            "alamat": item.get("keluarga", {}).get("alamat") or item.get("alamat"),
            "kecamatan": item.get("keluarga", {}).get("kecamatan") or item.get("kecamatan"),
            "kelurahan": item.get("keluarga", {}).get("kelurahan") or item.get("kelurahan"),
            
        })

    return data



def approve_pengusulan_service(id: str):
    res = supabase.table("pengusulan_bansos") \
        .select("*") \
        .eq("id", id) \
        .single() \
        .execute()

    item = res.data

    if not item:
        raise Exception("Data tidak ditemukan")

    aset = supabase.table("aset_keluarga") \
        .select("*") \
        .eq("no_kk", str(item["no_kk"])) \
        .limit(1) \
        .execute()

    aset_data = aset.data[0] if aset.data else None
    variabel_lengkap = aset_data and all(
        aset_data.get(f"v{index:02d}") is not None and
        str(aset_data.get(f"v{index:02d}")).strip() != ""
        for index in range(1, 40)
    )
    if not variabel_lengkap:
        raise ValueError("Validasi bansos tidak dapat dilakukan. Data 39 Variabel Aset DTSEN untuk keluarga ini belum lengkap.")

    # update status
    supabase.table("pengusulan_bansos") \
        .update({"status_pengusulan": "Layak"}) \
        .eq("id", id) \
        .execute()

    # insert ke penerima bansos
    supabase.table("pengusulan_bansos").insert({
        "no_kk": item["no_kk"],
        "jenis_bansos": item.get("jenis_bansos", "default")
    }).execute()

    return {"message": "Layak"}


def reject_pengusulan_service(id: str):
    res = supabase.table("pengusulan_bansos") \
        .select("no_kk") \
        .eq("id", id) \
        .single() \
        .execute()

    item = res.data
    if not item:
        raise Exception("Data tidak ditemukan")

    aset = supabase.table("aset_keluarga") \
        .select("*") \
        .eq("no_kk", str(item["no_kk"])) \
        .limit(1) \
        .execute()

    aset_data = aset.data[0] if aset.data else None
    variabel_lengkap = aset_data and all(
        aset_data.get(f"v{index:02d}") is not None and
        str(aset_data.get(f"v{index:02d}")).strip() != ""
        for index in range(1, 40)
    )
    if not variabel_lengkap:
        raise ValueError("Validasi bansos tidak dapat dilakukan. Data 39 Variabel Aset DTSEN untuk keluarga ini belum lengkap.")

    supabase.table("pengusulan_bansos") \
        .update({"status_pengusulan": "Tidak Layak"}) \
        .eq("id", id) \
        .execute()

    return {"message": "Tidak Layak"}












