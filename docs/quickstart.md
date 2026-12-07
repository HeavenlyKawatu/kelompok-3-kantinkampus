# Panduan Cepat (Quickstart) — KantinKampus

Panduan ini menjelaskan langkah menjalankan dan menguji seluruh microservices **KantinKampus** di lingkungan lokal menggunakan Docker Compose.

## 1. Prasyarat Perangkat Lunak

* **Git** (untuk menyalin repository)
* **Docker Desktop** (Engine aktif) & **Docker Compose v2**
* **Postman** atau **curl** (untuk pengujian endpoint REST API)

## 2. Langkah Menjalankan Sistem

1. **Salin repository dan masuk ke direktori proyek:**
   ```bash
   git clone [https://github.com/HeavenlyKawatu/kelompok-3-kantinkampus.git](https://github.com/HeavenlyKawatu/kelompok-3-kantinkampus.git)
   cd kelompok-3-kantinkampus
   ```

2. **Buat berkas konfigurasi `.env` dari contoh yang tersedia:**
   ```bash
   cp .env.example .env
   ```

3. **Bangun image dan jalankan seluruh container di latar belakang:**
   ```bash
   docker compose up --build -d
   ```

4. **Verifikasi seluruh container berstatus `healthy`:**
   ```bash
   docker compose ps
   ```

## 3. Daftar Port dan Alamat Layanan

| Layanan | URL Lokal | Keterangan |
| :--- | :--- | :--- |
| `menu-service` (Service A) | `http://localhost:8001/docs` | Manajemen daftar dan stok menu kantin |
| `order-service` (Service B) | `http://localhost:8002/docs` | Autentikasi JWT dan pemrosesan pesanan |
| `notification-service` (Service C) | `http://localhost:8003/docs` | Consumer event `order.created` dari RabbitMQ |
| RabbitMQ Management | `http://localhost:15672` | Dashboard antrean pesan (`guest` / `guest`) |
| Jaeger Tracing UI | `http://localhost:16686` | Pemantauan distributed trace lintas service |

## 4. Skenario Pengujian End-to-End

1. **Login sebagai Mahasiswa (`user`):**
   Kirim `POST http://localhost:8002/auth/login` dengan body `{"username": "mahasiswa1", "password": "rahasia123"}` untuk memperoleh `access_token`.
2. **Lihat Daftar Menu:**
   Kirim `GET http://localhost:8001/menus` untuk melihat daftar makanan yang tersedia beserta `id` menu.
3. **Buat Pesanan Baru (Alur B → A dan Event Asinkron):**
   Kirim `POST http://localhost:8002/orders` dengan header `Authorization: Bearer <token_user>` dan body `{"menu_id": 1, "quantity": 2}`.
   * `order-service` memvalidasi harga & stok ke `menu-service` secara sinkron.
   * `order-service` menerbitkan event `order.created` ke RabbitMQ yang langsung diproses oleh `notification-service`.
4. **Uji Otorisasi Peran (`403 Forbidden` vs `200 OK`):**
   * Kirim `PATCH http://localhost:8002/orders/1/status` memakai token `mahasiswa1` → sistem menolak dengan status **`403 Forbidden`**.
   * Login menggunakan akun pengelola (`adminkantin` / `admin123`), lalu ulangi `PATCH http://localhost:8002/orders/1/status` dengan body `{"status": "DIPROSES"}` → sistem mengembalikan **`200 OK`**.
5. **Uji Ketahanan Layanan (*Fault Tolerance*):**
   * Hentikan `menu-service` dengan perintah `docker compose stop menu-service`.
   * Kirim ulang `POST http://localhost:8002/orders` → `order-service` tetap aktif dan mengembalikan respons terstruktur **`503 Service Unavailable`** (RFC 9457) tanpa mengalami crash.
   * Nyalakan kembali service dengan `docker compose start menu-service`