# AQMS - Rencana Pengujian dan Quality Assurance

## 1. Tujuan Pengujian

Dokumen ini menjelaskan rencana pengujian sistem integrasi AQMS untuk memastikan seluruh modul dapat berkomunikasi, bertukar data, dan menjalankan fungsinya sesuai kebutuhan.

Tujuan pengujian:
- Memastikan komunikasi antar modul berjalan dengan baik.
- Memastikan data yang dikirim dan diterima memiliki format yang sesuai.
- Memastikan hasil analisis AI dapat diterima oleh Integration Layer.
- Memastikan Telegram Bot dapat menampilkan informasi monitoring dan hasil AI.
- Memastikan sistem dapat menangani kegagalan komunikasi.
- Memastikan sistem berjalan secara stabil.

Status: Draft - Belum dilaksanakan sepenuhnya.

## 2. Ruang Lingkup Pengujian

Pengujian mencakup:

1. Pengujian API AI 1.
2. Pengujian API AI 2.
3. Pengujian Integration Layer.
4. Pengujian integrasi Telegram Bot.
5. Pengujian pertukaran data antar modul.
6. Pengujian penanganan kesalahan.
7. Pengujian stabilitas sistem.

## 3. Pengujian API AI 1

PIC Modul: Farhan dan Panji  
PIC Integrasi: Choki

| No. | Skenario Pengujian | Hasil yang Diharapkan | Status |
|---|---|---|---|
| 1 | Memeriksa ketersediaan API AI 1 | API dapat diakses | Menunggu |
| 2 | Mengirim data parameter lingkungan | AI 1 menerima data dengan benar | Menunggu |
| 3 | Menjalankan analisis hubungan parameter | AI 1 menghasilkan hasil analisis | Menunggu |
| 4 | Memeriksa format respons JSON | Respons sesuai kontrak API | Menunggu |
| 5 | Mengirim data yang tidak valid | Sistem memberikan respons kesalahan | Menunggu |

Catatan: Pengujian disesuaikan setelah endpoint dan format API AI 1 dikonfirmasi.

## 4. Pengujian API AI 2

PIC Modul: Dimas dan Gheiza  
PIC Integrasi: Choki

| No. | Skenario Pengujian | Hasil yang Diharapkan | Status |
|---|---|---|---|
| 1 | Memeriksa ketersediaan API AI 2 | API dapat diakses | Menunggu |
| 2 | Mengirim data sensor ke endpoint `/api/detect` | AI 2 menerima data dengan benar | Menunggu |
| 3 | Menjalankan deteksi anomali | AI 2 menghasilkan hasil deteksi | Menunggu |
| 4 | Memeriksa hasil deteksi dalam format JSON | Respons sesuai kontrak API | Menunggu |
| 5 | Mengirim data sensor yang tidak valid | Sistem memberikan respons kesalahan | Menunggu |
| 6 | Mengakses endpoint `/api/model-info` | Informasi model dapat diterima | Menunggu |
| 7 | Memeriksa endpoint `/api/health` | Status layanan dapat diketahui | Menunggu |

## 5. Pengujian Integration Layer

PIC: Choki

| No. | Skenario Pengujian | Hasil yang Diharapkan | Status |
|---|---|---|---|
| 1 | Menguji koneksi ke sumber data monitoring | Data monitoring dapat diterima | Menunggu |
| 2 | Mengirim data ke AI 1 | Data berhasil dikirim | Menunggu |
| 3 | Mengirim data ke AI 2 | Data berhasil dikirim | Menunggu |
| 4 | Menerima hasil analisis AI 1 | Hasil analisis dapat diproses | Menunggu |
| 5 | Menerima hasil deteksi AI 2 | Hasil deteksi dapat diproses | Menunggu |
| 6 | Memeriksa konsistensi format data | Format data sesuai kontrak API | Menunggu |
| 7 | Menguji pencatatan aktivitas (logging) | Aktivitas komunikasi tercatat | Menunggu |

## 6. Pengujian Integrasi Telegram Bot

PIC Bot: Galang  
PIC Integrasi: Choki

| No. | Skenario Pengujian | Hasil yang Diharapkan | Status |
|---|---|---|---|
| 1 | Menguji koneksi Telegram Bot | Bot dapat diakses | Menunggu |
| 2 | Mengakses fitur Live Monitoring | Bot menampilkan data monitoring | Menunggu |
| 3 | Mengakses fitur View Anomaly | Bot menampilkan hasil deteksi AI 2 | Menunggu |
| 4 | Mengakses fitur Analisis Parameter | Bot menampilkan hasil analisis AI 1 | Menunggu |
| 5 | Mengakses laporan 10 menit terakhir | Bot menampilkan data sesuai periode | Menunggu |
| 6 | Mengakses laporan 1 jam terakhir | Bot menampilkan data sesuai periode | Menunggu |
| 7 | Mengakses informasi Uptime Device | Bot menampilkan informasi status perangkat | Menunggu |
| 8 | Menguji notifikasi anomali | Notifikasi dapat diterima pengguna | Menunggu |

## 7. Pengujian Penanganan Kesalahan

PIC: Choki

| No. | Skenario Pengujian | Hasil yang Diharapkan | Status |
|---|---|---|---|
| 1 | API AI tidak dapat diakses | Sistem mendeteksi kegagalan komunikasi | Menunggu |
| 2 | API memberikan respons yang tidak valid | Sistem menangani respons dengan aman | Menunggu |
| 3 | Terjadi timeout saat request | Sistem menjalankan mekanisme penanganan timeout | Menunggu |
| 4 | Terjadi kegagalan pengiriman data | Sistem mencatat kesalahan ke log | Menunggu |
| 5 | Layanan kembali tersedia | Komunikasi dapat dilanjutkan | Menunggu |

## 8. Pengujian Stabilitas Sistem

PIC: Choki

| No. | Skenario Pengujian | Hasil yang Diharapkan | Status |
|---|---|---|---|
| 1 | Menjalankan komunikasi antar modul berulang kali | Komunikasi tetap berjalan dengan baik | Menunggu |
| 2 | Mengirim beberapa data sensor secara berurutan | Data dapat diproses tanpa kesalahan | Menunggu |
| 3 | Memantau aktivitas sistem selama pengujian | Tidak ditemukan gangguan yang menghambat sistem | Menunggu |
| 4 | Memeriksa pencatatan aktivitas sistem | Log tersedia untuk kebutuhan pemeriksaan | Menunggu |

## 9. Dokumentasi Hasil Pengujian

Setiap pengujian harus mencatat:
- Tanggal pengujian.
- Modul yang diuji.
- Skenario pengujian.
- Hasil yang diharapkan.
- Hasil aktual.
- Status pengujian.
- Catatan atau masalah yang ditemukan.

Status pengujian:
- Menunggu: Pengujian belum dilakukan.
- Berhasil: Hasil sesuai dengan yang diharapkan.
- Gagal: Hasil tidak sesuai dengan yang diharapkan.
- Perlu Perbaikan: Ditemukan masalah yang harus diperbaiki.

## 10. Catatan

1. Pengujian dilakukan secara bertahap mengikuti kesiapan setiap modul.
2. Pengujian integrasi dilakukan setelah API masing-masing modul tersedia.
3. Setiap masalah yang ditemukan harus dicatat untuk proses perbaikan.
4. Hasil pengujian akan diperbarui selama proses pengembangan.
5. Sistem dinyatakan siap untuk tahap final setelah pengujian integrasi dan pengujian fungsional selesai dilakukan.