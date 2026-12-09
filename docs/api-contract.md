
# AQMS - API Contract

## 1. Overview

Dokumen ini mendefinisikan standar komunikasi dan pertukaran data antara AI 1, AI 2, Integration Layer, dan Telegram Bot.

Status: Draft - Belum disepakati seluruh tim.

## 2. API Communication Standard

Proposed communication:
- Protocol: HTTP/HTTPS
- API Style: REST API (if supported by each module)
- Data Format: JSON
- Request Method: GET / POST
- Content-Type: application/json

## 3. AI 1 API

PIC: Farhan dan Panji

### Endpoint
Status: Pending confirmation.

| Method | Endpoint | Description |
|---|---|---|
| Pending | Pending | Parameter relationship analysis |

### Expected Response (Example Only)

```json
{
  "analysis_type": "correlation",
  "device_id": "AQM-01",
  "parameters": ["PM10", "PM2.5"],
  "correlation_value": 0.87,
  "relationship": "strong_positive",
  "interpretation": "Strong positive relationship",
  "timestamp": "2026-12-09T10:30:00"
}
```

## 4. AI 2 API

PIC: Dimas dan Gheiza

### Endpoint
Status: Pending confirmation.

| Method | Endpoint | Description |
|---|---|---|
| Pending | Pending | Retrieve anomaly detection results |

### Expected Response (Example Only)

```json
{
  "device_id": "AQM-01",
  "parameter": "PM10",
  "value": 85.5,
  "anomaly_detected": true,
  "anomaly_type": "spike",
  "detection_method": "isolation_forest",
  "timestamp": "2026-12-09T10:30:00"
}
```

## 5. Telegram Bot Integration

PIC: Galang

### Communication Method
Status: Pending confirmation.

### Required Data
- Live monitoring data
- Anomaly detection results
- Parameter analysis results
- Historical monitoring data
- Device uptime

## 6. Error Response Standard

Proposed example:

```json
{
  "success": false,
  "message": "Service unavailable",
  "error_code": "SERVICE_UNAVAILABLE"
}
```

## 7. Notes

All endpoint names, request parameters, response fields, and communication methods are illustrative until agreed upon by the respective teams.
