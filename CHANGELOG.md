# Changelog

Seluruh perubahan penting pada proyek **KantinKampus** dicatat di berkas ini mengikuti format [Keep a Changelog](https://keepachangelog.com/id-ID/1.1.0/).

## [1.0.0] - 2026-12-07

### Added
- **Arsitektur Microservices:** Pemisahan sistem menjadi `menu-service` (Service A), `order-service` (Service B), dan `notification-service` (Service C) berbasis Python FastAPI dengan database SQLite masing-masing.
- **Komunikasi Sinkron & Asinkron:** Alur REST `order-service` → `menu-service` untuk validasi menu dan penerbitan event `order.created` melalui RabbitMQ ke `notification-service`.
- **Ketahanan Layanan:** Penerapan timeout, retry, dan circuit breaker/fallback saat `menu-service` tidak tersedia.
- **Keamanan & Error Handling:** Autentikasi berbasis JWT dengan dua peran (`user` dan `admin`), konfigurasi secret via environment variable, serta format error standar RFC 9457 Problem Details.
- **Deployment & Observabilitas:** Orkestrasi satu perintah menggunakan `compose.yaml`, health check per service, pipeline CI GitHub Actions (`ruff` + `pytest`), log JSON terstruktur dengan `X-Correlation-ID`, serta distributed tracing menggunakan Jaeger.
- **Dokumentasi Lengkap:** `README.md`, `docs/quickstart.md`, kontrak OpenAPI 3.0 & AsyncAPI 3.0, katalog error, 2 ADR, evaluasi ISO/IEC 25010, dan catatan penggunaan AI.