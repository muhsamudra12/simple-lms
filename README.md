# Simple LMS - Django & PostgreSQL Deployment with Docker

Proyek ini adalah implementasi **Simple LMS** menggunakan framework Django dan database PostgreSQL yang dijalankan sepenuhnya di dalam lingkungan Docker. Proyek ini disusun untuk memenuhi standar _best practice_ pengembangan aplikasi web modern.

## Fitur & Konfigurasi

- **Containerization:** Menggunakan Docker untuk memastikan environment yang konsisten.
- **Database:** PostgreSQL 15 sebagai sistem manajemen database relasional.
- **Service Orchestration:** Docker Compose untuk mengelola service `web` (Django) dan `db` (Postgres).
- **Security:** Konfigurasi environment variables untuk data sensitif.

## Struktur Proyek

Sesuai dengan deliverables tugas, struktur proyek diatur sebagai berikut:

```text
simple-lms/
├── config/              # Konfigurasi utama Django (Settings, URLs, WSGI)
├── manage.py            # Django utility
├── requirements.txt     # Python dependencies
├── Dockerfile           # Instruksi build image aplikasi
├── docker-compose.yml   # Orchestration services
├── .env.example         # Contoh template environment variables
└── README.md            # Dokumentasi proyek
```

## Cara Menjalankan Project
1. Persiapan
Pastikan Docker Desktop sudah berjalan di komputer Anda.

2. Build dan Up Container
Jalankan perintah berikut untuk membangun image dan menjalankan container di background:

docker-compose up -d --build

3. Inisialisasi Database (Migrasi)
Jalankan migrasi untuk membuat struktur tabel di PostgreSQL:

docker-compose exec web python manage.py migrate

4. Akses Aplikasi
Buka browser dan akses alamat berikut:

Django Welcome Page: http://localhost:8000

Django Admin:  http://localhost:8000/admin

## Konfigurasi Environment
Konfigurasi menggunakan variabel lingkungan di docker-compose.yml:
- DB_NAME: lms_db
- DB_USER: lms_user
- DB_PASS: lms_password
- DB_HOST: db (internal Docker network)

##  Bukti Pengujian (Screenshots)

### 1. Halaman Utama Django
![Django Welcome Page](screenshots/django-welcome.png)
*Halaman "The install worked successfully" menandakan Django berjalan dan ALLOWED_HOSTS sudah benar.*

### 2. Koneksi Database PostgreSQL
![Database Migration](screenshots/migration-ok.png)
*Output terminal menunjukkan semua migrasi berstatus OK, menandakan Django berhasil terhubung ke container PostgreSQL.*

### 3. Status Container Docker
![Docker Container Status](screenshots/docker-status.png)
*Menunjukkan container lms_web_container dan lms_db_container dalam status Running (Up).*



Developed by: [Muhammad Afrille Samudra]

