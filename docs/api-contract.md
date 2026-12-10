# AQMS - API Contract

## 1. Overview

Dokumen ini mendefinisikan standar komunikasi dan pertukaran data antara AI 1, AI 2, Integration Layer, dan Telegram Bot.

Tujuan dokumen:
- Menyamakan standar komunikasi antar modul.
- Menentukan format request dan response.
- Memastikan setiap modul dapat saling bertukar data.
- Menjadi acuan dalam proses integrasi dan pengujian sistem.

**Status:** Draft - Belum disepakati seluruh tim.

## 2. API Communication Standard

Proposed communication:
- Protocol: HTTP/HTTPS
- API Style: REST API
- Data Format: JSON
- Request Method: GET / POST
- Content-Type: application/json
- Timestamp Format: ISO 8601 with timezone

Catatan:
Standar komunikasi ini merupakan usulan awal dari Integration Layer dan masih dapat disesuaikan berdasarkan kebutuhan masing-masing modul.

## 3. AI 1 API

PIC: Farhan dan Panji

### 3.1 Overview

AI 1 bertugas melakukan analisis hubungan antarparameter lingkungan untuk menemukan pola dan hubungan antara parameter sensor AQMS.

Contoh analisis:
- Hubungan antara PM10 dan PM2.5.
- Korelasi antarparameter lingkungan.
- Pola perubahan parameter berdasarkan waktu.

### 3.2 Endpoint

Status: Pending confirmation.

| Method | Endpoint | Description |
|---|---|---|
| Pending | Pending | Parameter relationship analysis |

### 3.3 Expected Response (Example Only)

Contoh format hasil analisis yang diharapkan:

```json
{
  "analysis_type": "correlation",
  "device_id": "AQM-01",
  "parameters": ["PM10", "PM2.5"],
  "correlation_value": 0.87,
  "relationship": "strong_positive",
  "interpretation": "Strong positive relationship",
  "timestamp": "2026-12-09T10:30:00+07:00"
}
```

Catatan:
- Format response di atas merupakan contoh rancangan dari Integration Layer.
- Endpoint, parameter request, dan response sebenarnya masih menunggu konfirmasi tim AI 1.

## 4. AI 2 API

PIC: Dimas dan Gheiza

### 4.1 Overview

AI 2 bertugas melakukan deteksi anomali pada data sensor AQMS.

Metode deteksi yang digunakan:
- Isolation Forest
- Rule-Based Detection

Teknologi:
- Programming Language: Python
- Framework: Flask
- Libraries: pandas, numpy, scikit-learn, matplotlib, joblib

### 4.2 Available / Planned Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/health | Check AI service availability |
| POST | /api/detect | Receive sensor data and perform anomaly detection |
| GET | /api/model-info | Retrieve AI model information |

Status:
Endpoints tersebut merupakan endpoint yang direncanakan oleh tim AI 2. Implementasi mekanisme otomatis masih dalam proses pengembangan.

### 4.3 Proposed Request Format

Integration Layer mengirimkan data sensor ke AI 2 melalui endpoint:

`POST /api/detect`

Contoh request:

```json
{
  "device_id": "AQM-01",
  "timestamp": "2026-12-10T10:00:00+07:00",
  "sensor_data": {
    "suhu": 30.5,
    "kelembaban": 65,
    "pm10": 120,
    "pm25": 55,
    "barometer": 705,
    "tvoc": 120
  }
}
```

Catatan:
- Format request merupakan usulan dari Integration Layer.
- Parameter sensor disesuaikan dengan data monitoring AQMS.
- Dukungan seluruh parameter, terutama TVOC, masih perlu dikonfirmasi oleh tim AI 2.

### 4.4 Expected Response (Based on AI 2 Team Example)

Contoh response yang diberikan oleh tim AI 2:

```json
{
  "status": "success",
  "data": {
    "session_id": 52,
    "suhu": 30.5,
    "kelembaban": 65,
    "pm10": 120,
    "pm25": 55,
    "barometer": 705,
    "kategori_hybrid": "Anomali",
    "severity_score": 25.5,
    "severity_level": "Sedang",
    "metode_deteksi": "Rule-Based + AI"
  }
}
```

Catatan:
- Contoh response mengikuti format yang diberikan tim AI 2.
- Nama field dan struktur response masih dapat disesuaikan dengan kebutuhan integrasi.
- Field `session_id` merupakan field dari contoh tim AI 2. Pemetaan terhadap `device_id` dan `timestamp` perlu ditentukan jika diperlukan oleh Integration Layer.
- Contoh response belum menampilkan TVOC.

### 4.5 Detection Execution

Usulan mekanisme deteksi:

1. Data sensor baru tersedia dari sumber monitoring AQMS.
2. Integration Layer mengirimkan data sensor ke API AI 2.
3. AI 2 melakukan proses deteksi anomali.
4. AI 2 mengembalikan hasil deteksi dalam format JSON.
5. Integration Layer menerima dan meneruskan hasil deteksi ke modul yang membutuhkan.

Status: Proposed - Pending implementation and coordination.

### 4.6 Database Storage

Berdasarkan informasi dari tim AI 2:
- Data sensor saat ini tersimpan di MySQL melalui monitoring backend.
- Hasil deteksi dan evaluasi AI saat ini disimpan dalam file CSV di folder `outputs`.
- Penyimpanan hasil deteksi ke MySQL masih menjadi rencana dan belum diputuskan.

### 4.7 Notification Mechanism

AI 2 bertanggung jawab menyediakan hasil deteksi anomali melalui API.

Pengiriman notifikasi Telegram akan dikoordinasikan dengan Integration Layer dan tim Telegram Bot.

Mekanisme pengiriman notifikasi masih menunggu kesepakatan antara tim AI 2, Integration Layer, dan Telegram Bot.

## 5. Telegram Bot Integration

PIC: Galang

### 5.1 Communication Method

Status: Pending confirmation.

Telegram Bot bertugas menyediakan informasi monitoring dan hasil analisis kepada pengguna melalui Telegram.

### 5.2 Required Data

Data yang dibutuhkan oleh Telegram Bot:

- Live monitoring data.
- Anomaly detection results from AI 2.
- Parameter analysis results from AI 1.
- Historical monitoring data.
- Device uptime information.

### 5.3 Required Features

Telegram Bot direncanakan memiliki fitur:

1. Live Monitoring
2. View Anomaly
3. Analisis Parameter
4. Report 10 Menit Terakhir
5. Report 1 Jam Terakhir
6. Uptime Device

### 5.4 Integration Requirements

Telegram Bot perlu mendukung:
- Menerima atau mengambil data monitoring.
- Mengakses hasil deteksi anomali dari AI 2.
- Mengakses hasil analisis parameter dari AI 1.
- Menampilkan hasil analisis kepada pengguna.
- Mengirimkan notifikasi ketika ditemukan anomali.

Status: Pending confirmation from Telegram Bot team.

## 6. Error Response Standard

Integration Layer akan menggunakan format error response yang konsisten untuk menangani kegagalan komunikasi antar modul.

Proposed example:

```json
{
  "success": false,
  "message": "Service unavailable",
  "error_code": "SERVICE_UNAVAILABLE"
}
```

### 6.1 Proposed HTTP Status Codes

| HTTP Status | Description |
|---|---|
| 200 | Request successful |
| 400 | Bad request or invalid input |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Endpoint not found |
| 500 | Internal server error |
| 503 | Service unavailable |

Catatan:
Penggunaan status code akan disesuaikan dengan implementasi masing-masing API.

## 7. Integration Layer Responsibilities

PIC: Choki

Integration Layer bertanggung jawab mengatur komunikasi antara seluruh modul.

Tanggung jawab utama:

1. Mengambil atau menerima data sensor dari sumber monitoring.
2. Mendistribusikan data sensor ke AI 1 dan AI 2 sesuai kebutuhan.
3. Menerima hasil analisis dari AI 1.
4. Menerima hasil deteksi anomali dari AI 2.
5. Meneruskan hasil analisis ke Telegram Bot.
6. Menangani kegagalan komunikasi antar modul.
7. Menyediakan logging untuk kebutuhan debugging.
8. Melakukan pengujian integrasi antar modul.

## 8. Notes

1. Seluruh endpoint, request parameters, response fields, dan mekanisme komunikasi yang belum dikonfirmasi masih bersifat usulan.
2. Format response AI 2 pada dokumen ini mengacu pada contoh yang diberikan oleh tim AI 2.
3. Format request AI 2 merupakan rancangan awal dari Integration Layer.
4. Implementasi API harus mengikuti kontrak yang telah disepakati bersama.
5. Perubahan API dari masing-masing tim harus dikomunikasikan kepada Integration Layer.
6. Dokumen ini akan diperbarui seiring perkembangan implementasi dan kesepakatan teknis seluruh tim.

**Document Status:** Draft - In Progress.