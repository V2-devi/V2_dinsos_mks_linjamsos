from config.database import supabase, supabase_admin
from postgrest.exceptions import APIError
from services.email_service import send_approval_email, send_staff_account_email
from services.profile_service import insert_user_profile, normalize_profile_identifiers
import secrets



import random
import string


def get_users_service():

    try:

        result = (
            supabase
            .table("pengguna")
            .select("*")
            .execute()
        )

        return result.data

    except Exception as e:

        print("GET USERS ERROR:", str(e))

        return {
            "error": str(e)
        }


def generate_password(length=8):

    chars = string.ascii_letters + string.digits

    return ''.join(
        random.choice(chars)
        for _ in range(length)
    )


def create_staff(data):
    auth_user_id = None

    try:
        email = str(data.email).strip().lower()

        if not email:
            return {"error": "Email tidak boleh kosong."}

        existing_user = (
            supabase.table("pengguna")
            .select("id, email")
            .eq("email", email)
            .limit(1)
            .execute()
        )

        if getattr(existing_user, "data", None):
            return {"error": "Email sudah terdaftar di sistem. Gunakan email lain."}

        try:
            auth_users = supabase_admin.auth.admin.list_users()
            if getattr(auth_users, "users", None):
                for user in auth_users.users:
                    if getattr(user, "email", "").strip().lower() == email:
                        return {"error": "Email sudah terdaftar di Supabase Auth. Gunakan email lain."}
        except Exception:
            pass

        # ====================================
        # GENERATE PASSWORD RANDOM
        # ====================================
        temporary_password = secrets.token_hex(4)

        print("PASSWORD:", temporary_password)

        # ====================================
        # BUAT USER AUTH
        # ====================================
        auth_user = supabase_admin.auth.admin.create_user({
            "email": email,
            "password": temporary_password,
            "email_confirm": True
        })

        if hasattr(auth_user, "error") and auth_user.error:
            return {"error": getattr(auth_user.error, "message", "Gagal membuat akun auth di Supabase")}

        user = auth_user.user

        if not user:
            return {"error": "Gagal membuat akun auth"}

        auth_user_id = str(user.id)

        raw_status = str(data.status or "menunggu").strip().lower()
        is_active = raw_status in {"disetujui", "approved", "aktif", "active"}

        # ====================================
        # SIMPAN PROFILE
        # ====================================
        result = insert_user_profile({
            "id": auth_user_id,
            "email": email,
            "nama_lengkap": data.nama_lengkap,
            "nik": data.nik,
            "nip": data.nip,
            "role": data.role,
            "alamat": data.alamat,
            "no_hp": data.no_hp,
            "instansi": data.instansi,
            "alamat_instansi": data.alamat_instansi,
            "nama_kepala_dinas": data.nama_kepala_dinas,
            "nip_kepala_dinas": data.nip_kepala_dinas,
            "wilayah_kerja": data.wilayah_kerja,
            "status": "disetujui" if is_active else "menunggu",
            "is_active": is_active
        })

        if isinstance(result, dict) and result.get("error"):
            try:
                supabase_admin.auth.admin.delete_user(auth_user_id)
            except Exception as cleanup_error:
                print("AUTH CLEANUP ERROR:", str(cleanup_error))
            return {"error": result["error"]}

        if not result:
            try:
                supabase_admin.auth.admin.delete_user(auth_user_id)
            except Exception as cleanup_error:
                print("AUTH CLEANUP ERROR:", str(cleanup_error))
            return {"error": "Gagal menyimpan profil pengguna"}

        # ====================================
        # KIRIM EMAIL (TIDAK BOLEH MEMBLOCK CREATE USER)
        # ====================================
        try:
            send_staff_account_email(
                email,
                data.nama_lengkap,
                temporary_password,
                data.role
            )
        except Exception as email_error:
            print("CREATE STAFF EMAIL WARNING:", str(email_error))

        return result

    except Exception as e:
        print("CREATE STAFF ERROR:", str(e))
        if auth_user_id:
            try:
                supabase_admin.auth.admin.delete_user(auth_user_id)
            except Exception as cleanup_error:
                print("AUTH CLEANUP ERROR:", str(cleanup_error))
        return {"error": str(e)}




def update_user_service(user_id, data):

    try:

        print(f"DEBUG: Updating user {user_id} with data: {data}")

        payload = {}

        # =====================================
        # HANDLE PYDANTIC / DICT
        # =====================================
        if hasattr(data, "dict"):

            payload = data.dict(exclude_none=True)

        elif isinstance(data, dict):

            payload = {
                k: v for k, v in data.items()
                if v is not None
            }

        print("DEBUG PAYLOAD:", payload)

        # =====================================
        # HANDLE STATUS
        # =====================================
        approved = False

        if "status" in payload:
            raw_status = str(payload["status"]).strip().lower()

            if raw_status in ["disetujui", "approved", "active", "aktif"]:
                payload["status"] = "disetujui"
                payload["is_active"] = True
                approved = True
            elif raw_status in ["menunggu", "pending"]:
                payload["status"] = "menunggu"
                payload["is_active"] = False
            elif raw_status in ["ditolak", "rejected", "tolak"]:
                payload["status"] = "menunggu"
                payload["is_active"] = False
            else:
                payload["status"] = "menunggu"
                payload["is_active"] = False
        elif "is_active" in payload:
            payload["status"] = "disetujui" if bool(payload["is_active"]) else "menunggu"
            approved = bool(payload["is_active"])

        print("DEBUG FINAL PAYLOAD:", payload)

        if not payload:
            return {"error": "Tidak ada data untuk diupdate"}

        # =====================================
        # UPDATE DATABASE
        # =====================================
        result = (
            supabase
            .table("pengguna")
            .update(payload)
            .eq("id", str(user_id))
            .select("*")
            .execute()
        )

        print("DEBUG UPDATE RESULT:", result)

        # =====================================
        # CEK RESULT
        # =====================================
        if hasattr(result, 'error') and result.error:
            return {"error": str(result.error)}

        if not result.data:
            # Jika tidak ada data hasil update, cek apakah user memang ada
            existing = (
                supabase
                .table("pengguna")
                .select("*")
                .eq("id", str(user_id))
                .single()
                .execute()
            )

            if not existing.data:
                return {"error": "User tidak ditemukan"}

            # Update valid, tapi tidak ada perubahan baru untuk diterapkan.
            # Kembalikan data user saat ini sebagai respons sukses.
            return normalize_profile_identifiers(existing.data)

        # =====================================
        # EMAIL APPROVAL
        # =====================================
        if approved:

            user_result = (
                supabase
                .table("pengguna")
                .select("*")
                .eq("id", str(user_id))
                .single()
                .execute()
            )

            user_data = user_result.data

            print("DEBUG USER DATA:", user_data)

            try:

                send_approval_email(
                    user_data["email"],
                    user_data["nama_lengkap"]
                )

            except Exception as email_error:

                print("EMAIL ERROR:", str(email_error))

        return normalize_profile_identifiers(result.data)

    except Exception as e:

        print("DEBUG ERROR:", str(e))

        return {
            "error": str(e)
        }



def delete_user_service(user_id: str):
    try:
        normalized_user_id = str(user_id).strip()
        if not normalized_user_id:
            return {
                "success": False,
                "error": "ID user tidak boleh kosong"
            }

        profile_result = (
            supabase
            .table("pengguna")
            .select("id")
            .eq("id", normalized_user_id)
            .execute()
        )

        profiles = profile_result.data or []
        if not profiles:
            return {
                "success": False,
                "error": "User tidak ditemukan"
            }

        try:
            auth_delete_result = supabase_admin.auth.admin.delete_user(normalized_user_id)
        except Exception as auth_error:
            return {
                "success": False,
                "error": f"Gagal menghapus user dari Supabase Auth: {auth_error}"
            }

        if hasattr(auth_delete_result, "error") and auth_delete_result.error:
            auth_error = auth_delete_result.error
            return {
                "success": False,
                "error": f"Gagal menghapus user dari Supabase Auth: {getattr(auth_error, 'message', str(auth_error))}"
            }

        profile_delete_result = (
            supabase
            .table("pengguna")
            .delete()
            .eq("id", normalized_user_id)
            .execute()
        )

        if hasattr(profile_delete_result, "error") and profile_delete_result.error:
            return {
                "success": False,
                "error": f"Gagal menghapus profil pengguna: {getattr(profile_delete_result.error, 'message', str(profile_delete_result.error))}"
            }

        remaining_profile_result = (
            supabase
            .table("pengguna")
            .select("id")
            .eq("id", normalized_user_id)
            .execute()
        )

        if remaining_profile_result.data:
            return {
                "success": False,
                "error": "Profil pengguna masih tersisa setelah proses hapus"
            }

        return {
            "success": True,
            "data": [{"id": normalized_user_id, "deleted": True}]
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }



