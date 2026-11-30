# Tugas 9 (Pekan 9) — Cloud Delivery & Deployment Model

**Materi terkait:** Karakteristik esensial cloud computing (NIST SP 800-145), Deployment Model (Public/Private/Hybrid/Community), Service Model (IaaS/PaaS/SaaS).

> Bagian 2 mata kuliah ini murni **analisis & desain di atas kertas** — tidak ada biaya cloud sama sekali, karena tugas berhenti di tahap rekomendasi, bukan implementasi nyata (implementasi baru mulai Tugas 11).

## Studi Kasus

Pemerintah ingin membangun **Sistem Data Kependudukan** (nama, NIK, alamat, data biometrik) yang:
- Sangat **rahasia** (data pribadi warga negara, diatur UU Perlindungan Data Pribadi).
- Diakses oleh **ribuan instansi** (dukcapil daerah, kepolisian, bank untuk verifikasi KYC) dengan pola akses yang **tidak rata** (lonjakan saat musim pemilu/pendaftaran sekolah).
- Butuh **skalabilitas** agar tidak downtime saat lonjakan akses, tapi **tidak boleh** datanya berada di infrastruktur yang tidak terkendali penuh oleh negara.

## Tugas Kelompok

1. **Rekomendasikan Deployment Model** (Public / Private / Hybrid / Community Cloud) yang paling tepat untuk sistem ini. Jelaskan alasannya berdasarkan **karakteristik NIST** (on-demand self-service, broad network access, resource pooling, rapid elasticity, measured service) dikaitkan dengan kebutuhan kerahasiaan vs skalabilitas.
2. **Rekomendasikan Service Model** (IaaS / PaaS / SaaS) yang tepat untuk komponen-komponen berbeda dari sistem ini (boleh berbeda service model untuk komponen berbeda, mis. database inti vs portal publik untuk pengecekan status).
3. Jelaskan **minimal 2 risiko spesifik** dari pilihan kalian dan mitigasinya (mis. jika Hybrid Cloud dipilih: risiko sinkronisasi data antara private & public segment).
4. Bandingkan singkat dengan **satu alternatif yang kalian tolak** — kenapa alternatif itu kurang tepat (mis. kenapa Public Cloud murni ditolak, atau kenapa Private Cloud murni dianggap kurang skalabel).

## Jawaban Tugas Kelompok
1. ### Rekomendasi Deployment Model
Deployment Model yang kami pilih adalah Private Cloud karena Sistem Data Kependudukan mengelola data pribadi yang sangat sensitif, seperti NIK, alamat, dan biometrik penduduk. Private Cloud memungkinkan infrastruktur dikhususkan untuk pemerintah sehingga pengelolaan data, server, jaringan, dan kebijakan keamanan berada dalam kendali pemerintah.

Pemilihan ini juga sesuai dengan lima karakteristik NIST. On-demand self-service memungkinkan instansi menggunakan sumber daya sesuai kebutuhan, sedangkan broad network access mendukung akses dari berbagai instansi melalui jaringan yang aman. Resource pooling memungkinkan penggunaan sumber daya secara bersama dan terpusat. Rapid elasticity mendukung penyesuaian kapasitas ketika terjadi lonjakan akses, sementara measured service memungkinkan penggunaan sumber daya dipantau dan diukur.

Dengan demikian, Private Cloud dapat memberikan kendali lebih besar terhadap keamanan data sekaligus mendukung kebutuhan akses dan skalabilitas sistem. Namun, pemerintah tetap perlu menyiapkan kapasitas infrastruktur yang memadai agar layanan tidak mengalami downtime saat terjadi lonjakan akses.

2. ### Rekomendasi Service Model
Service Model yang direkomendasikan adalah kombinasi IaaS dan SaaS. IaaS digunakan untuk database inti kependudukan karena pemerintah membutuhkan kendali terhadap server, penyimpanan, dan konfigurasi infrastruktur yang menyimpan data sensitif penduduk. Sementara itu, SaaS digunakan untuk portal akses instansi agar pengguna dapat memanfaatkan aplikasi yang telah disediakan tanpa harus mengelola infrastruktur di belakangnya.

Kombinasi kedua model ini memungkinkan pemerintah mempertahankan kendali terhadap infrastruktur penyimpanan data sekaligus menyediakan layanan yang mudah digunakan oleh berbagai instansi.

3. ### Risiko dan mitigasi

- **Kapasitas tidak cukup saat lonjakan akses.** Permintaan verifikasi NIK dari banyak instansi saat pendaftaran sekolah atau pemilu dapat memenuhi kapasitas private cloud sehingga layanan menjadi lambat atau tidak tersedia. Pemerintah perlu memperkirakan kebutuhan berdasarkan pola akses, melakukan uji beban, menyiapkan kapasitas cadangan, serta memantau penggunaan agar sumber daya bisa ditambah sebelum mencapai batas. Elastisitas tetap dibatasi kapasitas fisik yang tersedia.
- **Akses data oleh pihak yang tidak berwenang.** Akun instansi yang dicuri atau memiliki hak akses berlebihan dapat digunakan untuk melihat data penduduk, termasuk biometrik. Hak akses perlu dibatasi sesuai tugas dan kebutuhan masing-masing instansi, disertai autentikasi multifaktor, enkripsi data, serta pencatatan dan pemeriksaan akses. Misalnya, layanan verifikasi bank cukup mengembalikan hasil cocok atau tidak cocok sesuai kewenangannya, bukan seluruh data biometrik.
- **Gangguan pusat data.** Kerusakan perangkat atau bencana pada pusat data dapat menghentikan pelayanan dan mengancam ketersediaan data. Mitigasinya adalah menyiapkan cadangan terenkripsi dan lokasi pemulihan yang tetap berada dalam kendali pemerintah, serta menguji proses pemulihan secara berkala.

4. ### Perbandingan dengan Public Cloud

Kelompok kami mempertimbangkan Public Cloud sebagai alternatif dari Private Cloud karena Public Cloud memiliki kapasitas sumber daya yang lebih fleksibel dan dapat disesuaikan ketika terjadi peningkatan akses. Hal ini dapat membantu menangani permintaan dari banyak instansi tanpa harus menyediakan seluruh infrastruktur sendiri.
Namun, Public Cloud murni kurang sesuai untuk Sistem Data Kependudukan karena infrastrukturnya dikelola oleh penyedia layanan, sehingga pemerintah tidak memiliki kendali penuh terhadap infrastruktur yang digunakan. Hal tersebut menjadi pertimbangan penting karena sistem menyimpan data sensitif, seperti NIK, alamat, dan biometrik penduduk, yang berdasarkan studi kasus harus berada pada infrastruktur yang sepenuhnya dikendalikan negara.
Oleh karena itu, kelompok kami memilih Private Cloud karena memberikan kendali lebih besar kepada pemerintah terhadap infrastruktur dan penyimpanan data kependudukan. Meskipun membutuhkan pengelolaan kapasitas dan pemeliharaan sendiri, Private Cloud dinilai lebih sesuai dengan kebutuhan kerahasiaan dan pengendalian data dalam sistem ini.

## Diagram rancangan
![Rancangan Private Cloud Kependudukan](bukti/diagram.png)

Diagram di atas menggambarkan rancangan Sistem Data Kependudukan menggunakan Private Cloud yang dikelola secara terpusat oleh pemerintah. Instansi pengguna, seperti Dukcapil daerah, kepolisian, bank untuk verifikasi KYC, dan instansi lainnya, mengakses layanan melalui jaringan aman. Akses tersebut dilengkapi kontrol akses dan autentikasi berbasis Role-Based Access Control (RBAC) agar setiap instansi hanya dapat menggunakan layanan sesuai kewenangannya.
Portal instansi berfungsi sebagai layanan aplikasi (SaaS), sedangkan server, komputasi, storage, dan jaringan virtual disediakan melalui Infrastruktur Cloud (IaaS) yang dikelola pemerintah. Database inti menyimpan data kependudukan, seperti NIK, alamat, dan biometrik, di dalam infrastruktur yang berada dalam kendali pemerintah.
Sistem juga dilengkapi Monitoring & Audit untuk memantau kapasitas, aktivitas, dan keamanan sistem. Database inti memiliki mekanisme backup data terenkripsi ke lokasi pemulihan pemerintah untuk membantu menjaga ketersediaan data apabila terjadi gangguan. Rancangan ini mendukung akses berbagai instansi, pengendalian data sensitif, serta kesiapan menghadapi peningkatan permintaan layanan. Diagram ini merupakan rancangan konseptual dan bukan bukti implementasi sistem.

## Anggota dan kontribusi

Kontribusi dicatat berdasarkan pekerjaan yang telah dilakukan; data NIM perlu dikonfirmasi kembali.

| Nama | NIM | Kontribusi Tugas 9 |
|---|---|---|
| Annisa Nur Shadrina | 103072400134 |  Penyusunan analisis risiko, perbandingan alternatif, dan skenario tandingan  |
| Alexandria Febrianti K.P  | 103072400086| Membuat diagram, menyusun analisis perbandingan alternatif |
| Wahyu Puji Riski Purwanto | 103072400050 | Menyusun rekomendasi deployment dan service model serta mencatat proses diskusi di jurnal. |

## Struktur Submission

```
tugas-09-cloud-delivery-deployment/
├── README.md      # Analisis lengkap (isi dengan poin 1-4 di atas)
├── JURNAL.md
└── bukti/          # (opsional) diagram pendukung
```

## Rubrik Penilaian (Tugas 9)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Ketepatan rekomendasi deployment model | 30% | Argumen berbasis karakteristik NIST, bukan sekadar "private cloud lebih aman" tanpa detail |
| Ketepatan rekomendasi service model | 25% | Pemetaan komponen sistem ke IaaS/PaaS/SaaS masuk akal |
| Analisis risiko & mitigasi | 25% | Risiko spesifik ke konteks data kependudukan (bukan risiko generik) |
| Perbandingan dengan alternatif yang ditolak | 20% | Argumen penolakan jelas dan berdasar |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI gambaran umum karakteristik NIST/deployment model untuk brainstorming; **tidak boleh** meminta AI menuliskan rekomendasi/analisis akhir yang tinggal ditempel ke `README.md`. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.


