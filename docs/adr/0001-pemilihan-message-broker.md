# ADR 0001: Pemilihan RabbitMQ sebagai Message Broker Asinkron

* **Status:** Diterima
* **Tanggal:** 2026-12-07
* **Konteks:** Ketika mahasiswa membuat pesanan melalui `order-service`, sistem perlu mengirimkan notifikasi pesanan baru ke `notification-service` tanpa membuat pengguna menunggu proses pengiriman notifikasi selesai dan tanpa menyebabkan `order-service` gagal apabila `notification-service` sedang sibuk atau restart.
* **Keputusan:** Menggunakan **RabbitMQ** (protokol AMQP 0-9-1) sebagai message broker dengan pola *publish/subscribe* untuk event `order.created`.
* **Alternatif yang Dipertimbangkan:**
  * *Panggilan REST Sinkron langsung ke `notification-service`:* Ditolak karena menciptakan ketergantungan erat (*tight coupling*) dan menambah latensi respons pembuatan pesanan.
  * *Apache Kafka:* Ditolak karena kebutuhan memori dan konfigurasi klaster terlalu berat untuk skala 3 microservices dalam satu lingkungan Docker Compose lokal.
* **Konsekuensi:**
  * **Positif:** Proses pembuatan pesanan tetap cepat dan pesan tetap tersimpan di antrean RabbitMQ meskipun `notification-service` sempat berhenti sementara.
  * **Negatif:** Menambah satu container infrastruktur (`rabbitmq`) yang harus dipantau health check-nya di `compose.yaml`.