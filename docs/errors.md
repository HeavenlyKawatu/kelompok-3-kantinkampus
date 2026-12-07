# Katalog Error — KantinKampus

Seluruh layanan pada sistem **KantinKampus** mengembalikan respons kesalahan menggunakan standar **Problem Details for HTTP APIs (RFC 9457)** dengan header `Content-Type: application/problem+json` agar mudah ditangani oleh klien dan ditelusuri melalui `correlation_id`.

## Struktur Respons Error

Setiap respons error mengikuti struktur JSON standar berikut:

```json
{
  "type": "[https://kantinkampus.local/errors/forbidden](https://kantinkampus.local/errors/forbidden)",
  "title": "Forbidden",
  "status": 403,
  "detail": "Akses ditolak. Peran 'user' tidak memiliki izin untuk mengubah status pesanan.",
  "instance": "/orders/1/status",
  "correlation_id": "9f8e7d6c-5b4a-3210-fedc-ba9876543210"
}