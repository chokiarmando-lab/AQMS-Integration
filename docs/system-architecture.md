
# AQMS - System Architecture

## 1. Project Overview

AQMS Integration merupakan sistem yang bertujuan menghubungkan tiga modul utama, yaitu AI 1, AI 2, dan Telegram Bot ke dalam satu ekosistem monitoring kualitas udara.

Peran Integration Layer adalah mengatur komunikasi, pertukaran data, dan memastikan setiap modul dapat bekerja dengan baik.

## 2. System Modules

### AI 1 - Environmental Parameter Relationship Analysis
Tim: Farhan dan Panji

Fungsi:
- Menganalisis hubungan antarparameter lingkungan.
- Mengidentifikasi pola hubungan antarparameter.
- Menghasilkan interpretasi hasil analisis.

Status: Menunggu konfirmasi teknis tim AI 1.

### AI 2 - Intelligent Sensor Anomaly Detection
Tim: Dimas dan Gheiza

Fungsi:
- Mendeteksi anomali data sensor.
- Mengidentifikasi spike, stuck value, dan pembacaan tidak wajar.
- Menghasilkan informasi dan peringatan anomali.

Teknologi awal:
- Python
- Scikit-learn
- Isolation Forest
- Rule-Based Detection

Status: Menunggu konfirmasi mekanisme integrasi.

### Telegram Bot
Tim: Galang

Fungsi:
- Live Monitoring
- View Anomaly
- Analisis Parameter
- Report 10 menit terakhir
- Report 1 jam terakhir
- Uptime Device

Status: Menunggu konfirmasi teknis tim Bot.

### Integration Layer
PIC: Choki

Fungsi:
- Menghubungkan komunikasi antar modul.
- Mengatur pertukaran data.
- Menyesuaikan format data.
- Menangani error komunikasi.
- Melakukan pengujian integrasi.

Status: Dalam tahap perancangan.

## 3. Initial Data Flow

1. Data sensor AQMS menjadi sumber data monitoring.
2. AI 1 memproses data untuk menganalisis hubungan antarparameter.
3. AI 2 memproses data untuk mendeteksi anomali.
4. Integration Layer mengatur pertukaran data antar modul.
5. Telegram Bot menampilkan informasi kepada pengguna.

Catatan: Alur komunikasi dan sumber data final menunggu kesepakatan seluruh tim.

## 4. Integration Requirements

- Setiap modul harus memiliki format pertukaran data yang disepakati.
- Mekanisme komunikasi antar modul harus terdokumentasi.
- Setiap API harus memiliki definisi endpoint dan HTTP method.
- Sistem harus memiliki penanganan error.
- Integrasi harus dapat diuji secara terpisah maupun menyeluruh.

## 5. Current Development Status

- [x] Project structure initialized
- [ ] Technical requirements collected
- [ ] System architecture finalized
- [ ] API contract defined
- [ ] Integration prototype developed
- [ ] Integration testing
- [ ] Final QA
