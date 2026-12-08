# Catatan Penggunaan Asisten AI — KantinKampus

Dokumen ini mencatat pemanfaatan asisten kecerdasan buatan (AI) selama proses perancangan, pengembangan, pengujian, dan penyusunan dokumentasi proyek **KantinKampus** sebagai bentuk transparansi akademik.

## 1. Log Pemanfaatan Asisten AI

| No | Tahap / Komponen | Bagian Peran | Tujuan Penggunaan AI | Verifikasi & Penyesuaian Manual oleh Kelompok |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Perancangan Arsitektur & Struktur Repository | Orang 1 (Koordinator & Arsitek) | Menyusun pembagian tanggung jawab 4 anggota tim, struktur direktori repository, serta kerangka awal `README.md` dan `docs/quickstart.md`. | Menyesuaikan nama repository (`kelompok-3-kantinkampus`), daftar endpoint, nomor port (`8001`–`8003`), serta alur pengujian sesuai lingkungan Docker lokal kelompok. |
| 2 | Kontrak API & Architecture Decision Records (ADR) | Orang 1 (Dokumentasi & QA) | Menyusun draf spesifikasi `docs/api/openapi.yaml`, `docs/api/asyncapi.yaml`, dan dua dokumen ADR (`0001` & `0002`). | Memeriksa kesesuaian skema JSON request/response, header `Authorization: Bearer`, dan nama event `order.created` agar identik dengan implementasi kode layanan. |
| 3 | Implementasi Logika Bisnis Microservices | Orang 2 (`menu-service` & `order-service`) | Membantu menyusun kerangka endpoint FastAPI, validasi stok menu, serta mekanisme *timeout* dan *retry* komunikasi HTTP antar-service. | Menguji seluruh endpoint menggunakan Postman, menyesuaikan aturan validasi jumlah pesanan, dan memverifikasi respons fallback saat `menu-service` dimatikan. |
| 4 | Integrasi Event Asinkron & Observabilitas | Orang 3 (`notification-service` & Tracing) | Membantu konfigurasi *consumer* RabbitMQ dan integrasi OpenTelemetry/Jaeger serta format log JSON dengan `X-Correlation-ID`. | Memverifikasi kemunculan *span* lintas service di antarmuka Jaeger (`http://localhost:16686`) dan memastikan kesamaan `correlation_id` pada output log container. |
| 5 | Keamanan JWT, Error Handling & Kontainerisasi | Orang 4 (DevOps & Security) | Membantu menyusun modul `security.py` (JWT RBAC), handler error standar RFC 9457 (`errors.py`), `Dockerfile`, dan `compose.yaml`. | Menguji skenario token kosong (`401`) dan perbedaan peran `user` vs `admin` (`403`), serta memastikan seluruh container berstatus `healthy` saat dijalankan. |
| 6 | Evaluasi Kualitas & Penyusunan Materi Presentasi | Orang 1 (Dokumentasi & QA) | Menyusun kerangka evaluasi kualitas berdasarkan standar ISO/IEC 25010 (`docs/evaluasi.md`) dan struktur alur presentasi (`docs/slide.pdf`). | Melengkapi bukti tangkapan layar aktual (`trace-jaeger.png` dan `log-correlation-id.png`) dari hasil eksekusi sistem kelompok. |

## 2. Prinsip Penggunaan yang Diterapkan

* **Validasi Eksekusi Nyata:** Seluruh kode, konfigurasi Docker, dan kontrak API yang dihasilkan dengan bantuan AI dijalankan dan diuji secara langsung pada lingkungan lokal kelompok sebelum digabungkan ke branch utama melalui Pull Request.
* **Keamanan Kredensial:** Tidak ada kunci rahasia (`JWT_SECRET_KEY`), kredensial akun pribadi, maupun data sensitif yang dimasukkan ke dalam prompt AI maupun disimpan secara *hardcode* di dalam repository.