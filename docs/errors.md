# Katalog Error — Standar RFC 9457 Problem Details

Seluruh layanan pada sistem **KantinKampus** mengembalikan respons kesalahan menggunakan format terstruktur **RFC 9457 (`application/problem+json`)** agar mudah ditangani oleh klien dan ditelusuri melalui `correlation_id`.

## Struktur Respons Error

```json
{
  "type": "[https://kantinkampus.local/errors/forbidden](https://kantinkampus.local/errors/forbidden)",
  "title": "Akses Ditolak",
  "status": 403,
  "detail": "Peran 'user' tidak memiliki izin untuk mengubah status pesanan.",
  "instance": "/orders/1/status",
  "correlation_id": "9f8e7d6c-5b4a-3210-fedc-ba9876543210"
}
```

## Daftar Kode Status Error

| Kode HTTP | `type` | Penyebab Umum | Contoh Skenario di KantinKampus |
| :--- | :--- | :--- | :--- |
| **400 Bad Request** | `/errors/bad-request` | Input tidak valid atau stok tidak mencukupi | Jumlah pesanan (`quantity`) bernilai `<= 0` atau melebihi stok menu di `menu-service`. |
| **401 Unauthorized** | `/errors/unauthorized` | Token JWT tidak disertakan, tidak valid, atau kedaluwarsa | Mengakses `POST /orders` atau `GET /orders` tanpa header `Authorization: Bearer <token>`. |
| **403 Forbidden** | `/errors/forbidden` | Pengguna terautentikasi tetapi perannya tidak berwenang | Akun dengan peran `user` (`mahasiswa1`) mencoba memanggil `PATCH /orders/{id}/status` yang khusus untuk `admin`. |
| **404 Not Found** | `/errors/not-found` | Sumber daya (menu atau pesanan) tidak ditemukan | Memesan `menu_id` yang tidak terdaftar atau membuka `GET /orders/{id}` dengan ID yang tidak ada. |
| **503 Service Unavailable** | `/errors/service-unavailable` | Layanan hilir (`menu-service`) tidak merespons setelah mekanisme retry & circuit breaker | Container `menu-service` dimatikan saat klien mengirim `POST /orders`. |