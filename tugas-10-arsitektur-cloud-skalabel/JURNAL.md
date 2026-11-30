# Jurnal Proses — Tugas 10

## Setup Nginx & multi-instance
- Konfigurasi: upstream Nginx diarahkan ke app1, app2, dan app3 pada port 8000. Docker Compose sudah menyediakan ketiga layanan tersebut dan variabel INSTANCE_ID masing-masing.
- Pemeriksaan awal: konfigurasi Compose lolos `docker compose config --quiet` dan fungsi respons aplikasi mengembalikan ID `app2` pada uji lokal.
- Pengujian lanjutan: Docker Compose berhasil membangun dan menjalankan app1, app2, app3, dan Nginx. Enam request berurutan melalui localhost:8080 menghasilkan app1, app2, app3, app1, app2, app3. Ini pemeriksaan dasar, bukan load test konkuren. Screenshot status container tersedia di `bukti/docker-compose-ps.png`.
- Kendala: Docker sempat meminta izin membaca Dockerfile; pada percobaan ulang build berhasil. Penyebab spesifik pesan izin sebelumnya belum diketahui. Atribut `version` yang usang dihapus dari Compose untuk menghilangkan peringatan.

## Hasil Load Test Horizontal (3 instance)
- Distribusi request per instance: ...

## Hasil Setelah Scale-up (4 instance)
- Distribusi request per instance: ...

## Hasil Vertical Scaling (1 instance besar)
- Latensi/kegagalan dibanding horizontal: ...

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 30 November 2026 | Codex | Meminta pembagian pekerjaan menjadi tiga bagian dan bantuan mengerjakan aplikasi serta load balancer tiga instance. | AI membantu menyusun pembagian pekerjaan, memberi step by step untuk konfigurasi Nginx, serta melakukan pemeriksaan awal. | Pembagian digunakan sebagai kerangka kerja kelompok.membantumenyusunstepbystepuntukpengerjaan         |
