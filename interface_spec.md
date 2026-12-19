# Sensor Monitor — Virtual Interface Specification

**Project:** Simulated Sensor Monitor (Task 01: Define interfaces)  
**Input:** `practice-data.csv` (24 synthetic practice records)  
**Version:** 1.0

## 1. Purpose and scope
Define a software-facing interface for simulated voltage, current and temperature readings. This is a data/interface contract only; it does not connect to physical hardware, a client, or a production system.

## 2. Record contract
One record represents one observation from one virtual sensor.

| Field | Type | Required | Contract / unit |
|---|---|---:|---|
| `sample_id` | string | yes | Unique sample identifier; preserve as text (e.g. `SAMPLE-0001`). |
| `timestamp` | string (ISO 8601) | yes | Date/time of observation. Supplied timestamps use UTC `Z`. |
| `sensor` | string enum | yes | `voltage`, `current`, or `temperature`. |
| `value` | finite number | yes | Reading in the sensor-specific unit below. |
| `threshold` | finite number | yes | Comparison threshold in the same unit as `value`. |
| `status` | string enum | yes | `open`, `pending`, or `closed`; preserved as supplied. |

## 3. Virtual sensor interfaces and units
The source dictionary calls `value` and `threshold` fictional practice values and does not define physical units. For a usable interface, this specification makes the following explicit **assumptions**:

| `sensor` | Interface meaning | Assumed unit for `value` and `threshold` |
|---|---|---|
| `voltage` | Virtual voltage reading | volts (V) |
| `current` | Virtual current reading | amperes (A) |
| `temperature` | Virtual temperature reading | degrees Celsius (°C) |

These units are proposed interface conventions, not verified properties of real devices or calibrated measurements. Do not compare values across different sensor types.

## 4. Validation rules
1. Input is a CSV table with the six exact field names above (additional fields may be ignored only if explicitly versioned; this implementation expects exactly these six).
2. Each row must contain non-empty `sample_id`, `timestamp`, `sensor`, and `status`.
3. `sample_id` must be unique within one input batch.
4. `timestamp` must parse as ISO 8601; UTC `Z` is accepted.
5. `sensor` must be one of `voltage`, `current`, `temperature`.
6. `value` and `threshold` must be finite numeric values. Missing values are errors; they are never silently filled.
7. `status` must be one of `open`, `pending`, `closed`.
8. No physical operating range is enforced because the supplied brief/dictionary provides no safe or valid ranges.

## 5. Decisions and limitations
- Original field names and supplied values are retained; no rows are filtered or silently repaired.
- The source dictionary does not define units, precision, sensor ranges, sampling accuracy, calibration, or status lifecycle semantics.
- Units above are clearly marked assumptions. Confirm them with a hardware/domain owner before using real sensors.
- `status` is treated as an opaque workflow label, not inferred from threshold comparisons.
- This is a simulated interface and validation exercise, not a safety monitor.
