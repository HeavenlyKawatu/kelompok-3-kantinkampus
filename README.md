# KantinKampus — Sistem Pemesanan Makanan Kantin (Kelompok 3)

Aplikasi berbasis arsitektur microservices untuk pemesanan makanan kantin kampus yang dibangun menggunakan **Python (FastAPI)**, **RabbitMQ**, **Docker Compose**, dan **Jaeger**.

## Anggota Kelompok dan Peran

| No | Nama Lengkap | NIM | Peran Utama | Tanggung Jawab |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Riskha Anna Maria Narua | 240211060120 | Koordinator, Arsitek, Dokumentasi & QA | Kontrak OpenAPI/AsyncAPI, ADR, dokumentasi, pengujian lintas laptop, bantuan Service A |
| 2 | Heavenly E. Kawatu | 240211060018| Backend & Integrasi | `order-service` (Service B), alur REST B → A, timeout, retry, circuit breaker/fallback |
| 3 | Chyntia Dewi Tomasoa | 240211060027 | Keamanan & Service A | Autentikasi JWT, otorisasi peran, format error RFC 9457, `menu-service` (Service A) |
| 4 | Stacy  V.T Rombepajung | 240211060016 | DevOps & Observabilitas | `Dockerfile`, `compose.yaml`, CI GitHub Actions, log JSON, correlation ID, Jaeger, `notification-service` (Service C) |

## Gambaran Arsitektur Sistem

```mermaid
flowchart LR
    Client[Client / Postman] -->|REST + JWT| OrderSvc[order-service :8002]
    OrderSvc -->|REST Sync + Retry/CB| MenuSvc[menu-service :8001]
    OrderSvc -->|Publish Event: order.created| Broker[(RabbitMQ :5672)]
    Broker -->|Consume Event| NotifSvc[notification-service :8003]
    OrderSvc -.->|OTLP Trace| Jaeger[Jaeger UI :16686]
    MenuSvc -.->|OTLP Trace| Jaeger
```

## Cara Menjalankan Sistem (Maksimal 5 Langkah)

1. **Clone repository** ke direktori lokal:
   ```bash
   git clone [https://github.com/HeavenlyKawatu/kelompok-3-kantinkampus.git](https://github.com/HeavenlyKawatu/kelompok-3-kantinkampus.git)
   cd kelompok-3-kantinkampus
   ```
2. **Salin konfigurasi environment** dari `.env.example` menjadi `.env`:
   ```bash
   cp .env.example .env
   ```
3. **Jalankan seluruh service dan broker** menggunakan Docker Compose:
   ```bash
   docker compose up --build -d
   ```
4. **Pastikan seluruh container berstatus `healthy`**:
   ```bash
   docker compose ps
   ```
5. **Akses layanan dan dashboard observabilitas**:
   * `menu-service` (Swagger UI): `http://localhost:8001/docs`
   * `order-service` (Swagger UI): `http://localhost:8002/docs`
   * `notification-service` (Swagger UI): `http://localhost:8003/docs`
   * Jaeger Tracing UI: `http://localhost:16686`

## Akun Uji Setiap Peran

| Peran (`role`) | Username | Password | Hak Akses Utama |
| :--- | :--- | :--- | :--- |
| `user` (Mahasiswa) | `mahasiswa1` | `rahasia123` | Melihat menu, membuat pesanan (`POST /orders`), melihat daftar/detail pesanan |
| `admin` (Pengelola Kantin) | `adminkantin` | `admin123` | Seluruh akses `user` + mengubah status pesanan (`PATCH /orders/{id}/status`) |

## Daftar Dokumentasi

* [Panduan Cepat (Quickstart)](docs/quickstart.md)
* [Kontrak REST API (OpenAPI 3.0)](docs/api/openapi.yaml)
* [Kontrak Event (AsyncAPI 3.0)](docs/api/asyncapi.yaml)
* [Katalog Error (RFC 9457 Problem Details)](docs/errors.md)
* [ADR 0001 — Pemilihan Message Broker](docs/adr/0001-pemilihan-message-broker.md)
* [ADR 0002 — Strategi Autentikasi dan Otorisasi](docs/adr/0002-strategi-autentikasi.md)
* [Laporan Evaluasi ISO/IEC 25010](docs/evaluasi.md)
* [Catatan Penggunaan AI](docs/penggunaan-ai.md)
* [Riwayat Perubahan (CHANGELOG)](CHANGELOG.md)