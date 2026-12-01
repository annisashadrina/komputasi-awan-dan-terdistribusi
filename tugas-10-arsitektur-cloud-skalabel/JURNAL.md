# Jurnal Proses — Tugas 10

## Setup Nginx & multi-instance
- Konfigurasi: upstream Nginx diarahkan ke app1, app2, dan app3 pada port 8000. Docker Compose sudah menyediakan ketiga layanan tersebut dan variabel INSTANCE_ID masing-masing.
- Pemeriksaan awal: konfigurasi Compose lolos `docker compose config --quiet` dan fungsi respons aplikasi mengembalikan ID `app2` pada uji lokal.
- Pengujian lanjutan: Docker Compose berhasil membangun dan menjalankan app1, app2, app3, dan Nginx. Enam request berurutan melalui localhost:8080 menghasilkan app1, app2, app3, app1, app2, app3. Ini pemeriksaan dasar, bukan load test konkuren. Screenshot status container tersedia di `bukti/docker-compose-ps.png`.
- Kendala: Docker sempat meminta izin membaca Dockerfile; pada percobaan ulang build berhasil. Penyebab spesifik pesan izin sebelumnya belum diketahui. Atribut `version` yang usang dihapus dari Compose untuk menghilangkan peringatan.

## Hasil Load Test Horizontal (3 instance)
- Distribusi request per instance:
- Pada konfigurasi tiga instance, pengujian dilakukan dengan mengirimkan 300 request secara bersamaan menggunakan concurrency 30. Hasil pengujian mencatat waktu penyelesaian sebesar 1,32 detik. Pembagian beban menunjukkan hasil yang seimbang, dengan app2, app1, dan app3 masing-masing memproses 100 request. Hal ini memperlihatkan bahwa ketiga instance dapat bekerja secara bersamaan dalam menangani permintaan yang masuk melalui Nginx.

## Hasil Setelah Scale-up (4 instance)
- Distribusi request per instance: 
- Pengujian dilakukan menggunakan 300 request dengan concurrency sebanyak 30. Hasil pengujian menunjukkan bahwa distribusi request terbagi secara merata ke empat instance, yaitu app1, app2, app3, dan app4. Masing-masing instance menangani 75 request atau 25% dari total request. Pengujian berhasil diselesaikan dalam waktu 1,31 detik. Hasil ini menunjukkan bahwa konfigurasi load balancing Nginx mampu mendistribusikan beban secara merata pada empat instance aplikasi.

## Hasil Vertical Scaling (1 instance besar)
- Latensi/kegagalan dibanding horizontal:
- Pengujian menggunakan satu instance aplikasi dengan alokasi sumber daya yang lebih besar, yaitu 2 CPU dan 1 GB RAM. Dari total 300 request yang dikirim dengan concurrency 30, seluruh permintaan ditangani oleh app1. Proses pengujian berlangsung selama 1,10 detik. Hasil ini menunjukkan bahwa satu instance dengan kapasitas sumber daya yang ditingkatkan mampu menangani seluruh beban pengujian tanpa perlu membagi permintaan ke beberapa instance.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 30 November 2026 | Codex | Meminta pembagian pekerjaan menjadi tiga bagian dan bantuan mengerjakan aplikasi serta load balancer tiga instance. | AI membantu menyusun pembagian pekerjaan, memberi step by step untuk konfigurasi Nginx, serta melakukan pemeriksaan awal. | Pembagian digunakan sebagai kerangka kerja kelompok.membantumenyusunstepbystepuntukpengerjaan         |
