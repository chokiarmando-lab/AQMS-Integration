# Laporan Perkembangan Integrasi AQMS

**Tanggal:** 12 Desember 2026  
**Penanggung Jawab:** Choki  
**Peran:** Integrasi Sistem dan Pengujian Kualitas  
**Status:** Pengujian Integrasi AI 2 — Dalam Proses

## 1. Pekerjaan yang Telah Dilakukan

Pada tanggal 12 Desember 2026, pekerjaan difokuskan pada pemeriksaan dan pengujian komunikasi antara Integration Layer dengan AI 2.

Berikut kegiatan yang telah dilakukan:

1. Mengunduh repositori AI 2 untuk memeriksa struktur dan implementasi kode.
2. Memeriksa implementasi API AI 2 dan alur proses deteksi anomali.
3. Membuat lingkungan virtual Python terpisah untuk menjalankan AI 2.
4. Memasang seluruh pustaka yang dibutuhkan oleh layanan AI 2.
5. Mengatasi masalah ketidakcocokan versi Scikit-learn dengan model yang telah disimpan.
6. Mengatur alamat layanan AI 2 pada konfigurasi Integration Layer.
7. Membuat dan menguji `AI2Client` sebagai penghubung antara Integration Layer dan AI 2.
8. Membuat dan menguji `MonitoringService` untuk meneruskan data sensor ke AI 2.

## 2. Hasil Pemeriksaan API AI 2

Berdasarkan pemeriksaan kode sumber, API AI 2 saat ini memiliki dua endpoint:

| Metode | Endpoint | Fungsi |
|---|---|---|
| GET | `/` | Memeriksa status layanan AI 2 |
| POST | `/predict` | Mengirim data sensor untuk proses deteksi anomali |

Parameter sensor yang dibutuhkan:

- `suhu`
- `kelembaban`
- `pm10`
- `pm25`
- `barometer`

Temuan tambahan:

1. AI 2 menggunakan metode gabungan Rule-Based Detection dan Isolation Forest.
2. Data sensor yang dikirim melalui API disimpan terlebih dahulu ke basis data SQLite.
3. Proses deteksi menggunakan riwayat data sensor dengan batas maksimal 500 data.
4. Model menggunakan fitur tambahan berdasarkan riwayat data, seperti perubahan nilai sensor, durasi nilai tidak berubah, dan jeda waktu antardata.
5. API menghasilkan informasi status deteksi, hasil AI, hasil Rule-Based, dan keterangan anomali.

## 3. Hasil Pengujian Integrasi

### 3.1 Pengujian Koneksi AI 2

**Hasil: BERHASIL**

Integration Layer berhasil terhubung dengan layanan AI 2 melalui `AI2Client`.

Layanan AI 2 memberikan respons berupa informasi status layanan, model yang digunakan, dan daftar parameter sensor yang didukung.

### 3.2 Pengujian Pengiriman Data Sensor

**Hasil: BERHASIL**

Integration Layer berhasil mengirimkan data sensor ke endpoint `/predict` milik AI 2.

Data yang dikirim terdiri dari:

- Suhu: 30,5
- Kelembaban: 65
- PM10: 40
- PM2.5: 20
- Barometer: 705

AI 2 berhasil menerima data dan mengembalikan hasil deteksi dalam format JSON.

### 3.3 Pengujian MonitoringService

**Hasil: BERHASIL**

Pengujian dilakukan melalui `MonitoringService` untuk memastikan bahwa layanan tersebut dapat meneruskan data sensor melalui `AI2Client` dan menerima hasil deteksi dari AI 2.

Respons yang berhasil diterima mencakup:

- Data sensor.
- Kategori hasil deteksi.
- Hasil prediksi AI.
- Hasil deteksi Rule-Based.
- Status anomali.
- Keterangan anomali.
- Waktu pencatatan data.

Dengan demikian, komunikasi antara Integration Layer dan AI 2 telah berhasil diuji melalui MonitoringService.

## 4. Temuan dan Catatan Pengujian

Selama pengujian ditemukan bahwa data sensor dengan nilai yang sama dapat menghasilkan keputusan deteksi yang berbeda.

Pada pengujian pertama, AI 2 memberikan hasil `Normal`.

Pada pengujian berikutnya, AI 2 memberikan hasil `Hybrid AI`, dengan rincian:

- `ai_anomaly`: true
- `rule_based_anomaly`: false
- `hybrid_anomaly`: true

Perbedaan tersebut menunjukkan bahwa hasil deteksi dari komponen AI berubah, sedangkan komponen Rule-Based tidak mendeteksi anomali.

Salah satu kemungkinan penyebabnya adalah penggunaan fitur berbasis riwayat dan waktu dalam proses deteksi.

**Catatan:** Temuan ini belum dapat disimpulkan sebagai kesalahan model. Perlu dilakukan konfirmasi dengan pengembang AI 2 mengenai pengaruh riwayat data, mekanisme pembentukan fitur, dan kondisi pengujian yang diharapkan.

Pengujian berikutnya sebaiknya menggunakan lingkungan data pengujian terpisah atau urutan data yang telah ditentukan agar hasilnya lebih mudah dibandingkan.

## 5. Status Integrasi Telegram Bot

Sampai saat ini, file penghubung Telegram Bot pada Integration Layer, yaitu `telegram_bot.py`, masih belum diimplementasikan.

Hal ini karena mekanisme komunikasi dengan Telegram Bot masih menunggu konfirmasi dari pengembang Telegram Bot.

Beberapa hal yang perlu dikonfirmasi:

1. Apakah Telegram Bot menyediakan endpoint API untuk menerima notifikasi dari Integration Layer?
2. Apakah Integration Layer akan mengirimkan pesan secara langsung menggunakan Telegram Bot API?
3. Bagaimana format data notifikasi yang harus dikirimkan?
4. Bagaimana respons yang diberikan setelah pesan berhasil dikirim?

Implementasi penghubung Telegram Bot akan dilakukan setelah mekanisme komunikasi disepakati.

## 6. Rekapitulasi Kemajuan

| Komponen | Status |
|---|---|
| Pemeriksaan kode sumber AI 2 | Selesai |
| Persiapan lingkungan AI 2 | Selesai |
| Koneksi Integration Layer ke AI 2 | Berhasil diuji |
| Pengiriman data sensor ke AI 2 | Berhasil diuji |
| AI2Client | Berhasil diuji |
| MonitoringService | Berhasil diuji |
| Konfirmasi kontrak API AI 2 | Perlu dikonfirmasi |
| Penghubung Telegram Bot | Belum diimplementasikan |
| Pengujian menyeluruh hingga notifikasi Telegram | Belum dilakukan |

## 7. Rencana Pekerjaan Berikutnya

1. Mengonfirmasi mekanisme komunikasi Telegram Bot dengan pengembang terkait.
2. Menyesuaikan dokumentasi kontrak API berdasarkan implementasi aktual AI 2.
3. Mengonfirmasi perbedaan hasil prediksi AI 2 dengan pengembang AI 2.
4. Menentukan metode pengujian menggunakan data yang terkontrol.
5. Mengimplementasikan penghubung Telegram Bot setelah mekanisme komunikasi disepakati.
6. Melakukan pengujian menyeluruh mulai dari pengiriman data sensor, proses deteksi AI 2, hingga pengiriman notifikasi Telegram.

## 8. Kesimpulan

Pekerjaan integrasi pada tanggal 12 Desember 2026 berhasil mencapai tahap pengujian komunikasi antara Integration Layer dan AI 2.

Komponen `AI2Client` dan `MonitoringService` telah berhasil digunakan untuk mengirimkan data sensor dan menerima hasil deteksi dari AI 2.

Namun, masih terdapat beberapa hal yang perlu ditindaklanjuti, khususnya mengenai konsistensi hasil prediksi AI 2, penyesuaian kontrak API, dan mekanisme komunikasi dengan Telegram Bot.

Pengembangan selanjutnya akan difokuskan pada penyelesaian komunikasi antarkomponen dan pengujian integrasi secara menyeluruh.