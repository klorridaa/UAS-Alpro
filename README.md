# UAS Praktikum Algoritma dan Pemrograman

Repository ini berisi lima program Python yang dibuat untuk memenuhi soal Ujian Akhir Semester Praktikum Algoritma dan Pemrograman.

## Struktur File

| File | Deskripsi |
| --- | --- |
| `soal-1.py` | Mengelola himpunan IP blacklist dan IP aktif, serta menghasilkan skor risiko acak untuk menentukan IP kritis. |
| `soal-2.py` | Mensimulasikan proses login, menangani username kosong dan password lemah, serta mencatat hasil ke `login_audit.log`. |
| `soal-3.py` | Mendemonstrasikan pembuatan class, protected attribute, property, setter, dan validasi nilai port SSH. |
| `soal-4.py` | Mendemonstrasikan abstract class, inheritance, polymorphism, dan perulangan pada objek serangan. |
| `soal-5.py` | Membuat data log acak menggunakan NumPy dan Pandas, menghitung rata-rata waktu respons, serta menyaring log berstatus `500`. |
| `login_audit.log` | Catatan hasil percobaan login dari `soal-2.py`. |

## Persyaratan

- Python 3
- Library `numpy`
- Library `pandas`

Library tambahan hanya diperlukan untuk menjalankan `soal-5.py`.

## Instalasi

Masuk ke folder repository, lalu instal library yang dibutuhkan:

```powershell
python -m pip install numpy pandas
```

## Cara Menjalankan

Jalankan salah satu file melalui terminal:

```powershell
python soal-1.py
python soal-2.py
python soal-3.py
python soal-4.py
python soal-5.py
```

Pastikan terminal berada pada direktori repository agar `login_audit.log` dibuat pada lokasi yang benar.

## Ringkasan Fungsi

### Soal 1 - Analisis IP

- Menyimpan minimal sepuluh IP pada sebuah `set` blacklist.
- Membuat lima IP dari blacklist dan lima IP aman sebagai IP aktif.
- Mencari IP aktif yang tercantum dalam blacklist menggunakan operasi intersection.
- Membuat skor risiko acak dari `0` sampai `10`.
- Menampilkan IP kritis dengan skor risiko minimal `7`.

### Soal 2 - Audit Login

- Membuat exception khusus `PasswordLemahError`.
- Memvalidasi username yang tidak boleh kosong.
- Memastikan password minimal delapan karakter.
- Menjalankan minimal dua puluh percobaan akun.
- Menampilkan hasil pada terminal dan mencatat aktivitas ke `login_audit.log`.

### Soal 3 - Validasi Port SSH

- Membuat class `TargetServer`.
- Menyimpan port pada protected attribute `_port_ssh`.
- Memvalidasi port agar berupa integer dan berada dalam rentang `1-65535`.
- Menunjukkan penanganan error saat pengguna mencoba menetapkan port `70000`.

### Soal 4 - Hierarki Serangan

- Membuat abstract class `CyberAttack`.
- Membuat class turunan `DDoS` dan `Phishing`.
- Mengimplementasikan method `launch_attack()` pada setiap class turunan.
- Menjalankan semua objek serangan melalui satu perulangan.

### Soal 5 - Analisis Log

- Membuat dua puluh lima data log acak.
- Menyimpan data ke Pandas `DataFrame`.
- Menghitung rata-rata `response_time` menggunakan NumPy.
- Menyaring data yang memiliki `status_code` bernilai `500`.
