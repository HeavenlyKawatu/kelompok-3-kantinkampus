# ADR 0002: Strategi Autentikasi dan Otorisasi Menggunakan JWT Berbasis Peran

* **Status:** Diterima
* **Tanggal:** 2026-12-07
* **Konteks:** Endpoint pada sistem KantinKampus memiliki batasan akses berbeda antara mahasiswa (`user`) yang hanya boleh melihat menu serta membuat/melihat pesanan, dan pengelola kantin (`admin`) yang berwenang mengubah status pemrosesan pesanan.
* **Keputusan:** Menerapkan autentikasi *stateless* berbasis **JSON Web Token (JWT)** dengan algoritma `HS256` yang memuat klaim `sub` (username) dan `role` (`user` atau `admin`), dengan `JWT_SECRET_KEY` disimpan di `.env`.
* **Alternatif yang Dipertimbangkan:**
  * *Session berbasis cookie di memori server:* Ditolak karena menyulitkan pembagian sesi antar container microservices yang terpisah.
  * *API Key statis tunggal:* Ditolak karena tidak dapat membedakan identitas maupun hak akses antara peran `user` dan `admin`.
* **Konsekuensi:**
  * **Positif:** Validasi hak akses (`401 Unauthorized` dan `403 Forbidden`) berjalan cepat tanpa perlu kueri sesi berulang ke database pada setiap permintaan.
  * **Negatif:** Perubahan peran pengguna baru berlaku setelah token lama kedaluwarsa atau pengguna melakukan login ulang.