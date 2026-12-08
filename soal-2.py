import logging

# a. Konfigurasi logging ke file login_audit.log
logging.basicConfig(
    filename="login_audit.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# b. Custom exception
class PasswordLemahError(Exception):
    """Dilempar jika password kurang dari 8 karakter."""
    pass

# c. Fungsi proses_login
def proses_login(username, password):
    if not username:
        raise ValueError("Username tidak boleh kosong!")
    if len(password) < 8:
        raise PasswordLemahError("Password terlalu pendek (minimal 8 karakter)!")
    logging.info(f"Login berhasil: {username}")
    print(f"Login berhasil: {username}")

# d. Minimal 20 percobaan dengan akun berbeda
akun_list = [
    ("admin", "123"),            # password lemah (sesuai soal)
    ("budi", "budi12345"),
    ("siti", "abc"),
    ("", "password123"),         # username kosong
    ("andi", "andi2026!"),
    ("dewi", "dewi"),
    ("rina", "rina@12345"),
    ("joko", "joko1"),
    ("fachri", "fachri2026"),
    ("lina", "lina"),
    ("tono", "tono123456"),
    ("maya", "maya12"),
    ("", "kosong123"),           # username kosong
    ("eko", "eko@secure99"),
    ("putri", "putri7"),
    ("agus", "agus12345678"),
    ("nina", "nina"),
    ("doni", "doni#2026"),
    ("wati", "wati99"),
    ("hadi", "hadi_kuat_01"),
    ("rudi", "rudi"),
]

for username, password in akun_list:
    try:
        proses_login(username, password)
    except ValueError as e:
        logging.warning(f"Login gagal: {e}")
        print(f"[WARNING] Login gagal: {e}")
    except PasswordLemahError as e:
        logging.warning(f"Login gagal: {e}")
        print(f"[WARNING] Login gagal: {e}")