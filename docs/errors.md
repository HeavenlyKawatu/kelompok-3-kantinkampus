# Katalog Error — KantinKampus

Seluruh layanan pada sistem **KantinKampus** mengembalikan respons kesalahan menggunakan standar **Problem Details for HTTP APIs (RFC 9457)** dengan header `Content-Type: application/problem+json`.

## Daftar Kode Status Error

| Kode HTTP | Type URI | Title | Penyebab Umum |
| :--- | :--- | :--- | :--- |
| **400** | `https://kantinkampus.local/errors/bad-request` | Bad Request | Permintaan tidak dapat diproses (misalnya stok menu habis). |
| **401** | `https://kantinkampus.local/errors/unauthorized` | Unauthorized | Kredensial login salah, header `Authorization` tidak ada, atau token JWT tidak valid/kedaluwarsa. |
| **403** | `https://kantinkampus.local/errors/forbidden` | Forbidden | Pengguna sudah login, tetapi perannya (`user`) tidak memiliki izin mengakses endpoint khusus `admin`. |
| **404** | `https://kantinkampus.local/errors/not-found` | Not Found | Data menu atau pesanan dengan ID yang diminta tidak ditemukan. |
| **422** | `https://kantinkampus.local/errors/validation-error` | Unprocessable Entity | Tipe data atau format field JSON pada body request tidak sesuai skema. |
| **503** | `https://kantinkampus.local/errors/service-unavailable` | Service Unavailable | Layanan pendukung (`menu-service`) sedang tidak aktif dan circuit breaker/fallback aktif. |
| **500** | `https://kantinkampus.local/errors/internal-server-error` | Internal Server Error | Kesalahan tak terduga pada server internal. |

## Contoh Respons Problem Details

### 1. Akses Tanpa Token atau Token Tidak Valid (`401 Unauthorized`)
```json
{
  "type": "[https://kantinkampus.local/errors/unauthorized](https://kantinkampus.local/errors/unauthorized)",
  "title": "Unauthorized",
  "status": 401,
  "detail": "Token autentikasi tidak ditemukan. Sertakan header Authorization: Bearer <token>.",
  "instance": "/orders"
}

{
  "type": "[https://kantinkampus.local/errors/forbidden](https://kantinkampus.local/errors/forbidden)",
  "title": "Forbidden",
  "status": 403,
  "detail": "Akses ditolak. Endpoint ini hanya dapat diakses oleh peran admin.",
  "instance": "/orders/1/status"
}