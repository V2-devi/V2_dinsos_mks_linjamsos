from supabase import create_client
from dotenv import load_dotenv
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(dotenv_path=BASE_DIR / ".env") # ✅ Wajib load sebelum os.getenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SERVICE_ROLE_KEY = (
	os.getenv("SUPABASE_SERVICE_ROLE_KEY")
	or os.getenv("SUPABASE_KEY")
)
SUPABASE_BUCKET = os.getenv("SUPABASE_BUCKET") # ✅ Nama harus sama dengan .env
SUPABASE_BUCKET_DOKUMEN = os.getenv("SUPABASE_BUCKET_DOKUMEN") # ✅

if not SUPABASE_URL:
	raise RuntimeError("SUPABASE_URL belum dikonfigurasi")
if not SUPABASE_SERVICE_ROLE_KEY:
	raise RuntimeError(
		"SUPABASE_SERVICE_ROLE_KEY belum dikonfigurasi"
	)

print("URL =", SUPABASE_URL)
print("BUCKET =", SUPABASE_BUCKET)
print("BUCKET_DOKUMEN =", SUPABASE_BUCKET_DOKUMEN)

supabase = create_client(SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY)
# Klien khusus operasi Admin Auth. Jangan gunakan klien ini untuk sesi login
# pengguna biasa, karena sign-in dapat mengganti sesi pada klien tersebut.
supabase_admin = create_client(SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY)