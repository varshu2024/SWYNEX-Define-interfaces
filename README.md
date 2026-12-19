# README — Simulated Sensor Monitor

## Deliverables
- `interface_spec.md` — interface contract, units, validation rules, assumptions and limitations.
- `sensor_readings_working.csv` — separate working copy of the supplied 24-row practice data; unchanged values and field names.
- `validation_results.csv` — three tests using the supplied validation-template columns.
- `validate_sensor_data.py` — reproducible local validator and demonstration.
- `validation_run.txt` — captured output from the demonstration.
- `original_input_snapshot.csv` — preserved copy of the supplied input for comparison.

## Inputs and provenance
The project uses only the supplied synthetic practice input and clearly labeled synthetic test cases. No external services, credentials, personal information, hardware, or production systems are used. The data dictionary describes `value` and `threshold` as fictional practice values but does not specify physical units. The interface therefore proposes V, A and °C by sensor type as assumptions; see `interface_spec.md`.

## Setup
Requirements: Python 3.9+ and pandas are **not** required. The validator uses only the Python standard library.
Run from this folder:
```bash
python validate_sensor_data.py
```

## Workflow
1. Preserve `original_input_snapshot.csv`.
2. Create `sensor_readings_working.csv` as a separate copy without altering the records.
3. Validate the normal input.
4. Validate an empty input and a synthetic invalid-sensor case.
5. Record expected and observed results in `validation_results.csv` and `validation_run.txt`.

## Limitations
This contract is for simulated data only. Units are assumptions, not source-defined facts. There are no source-defined physical ranges, precision tolerances, calibration requirements, or status meanings. The validator checks data shape and declared enumerations, not whether readings are physically plausible.

## Screenshots & Output Visuals

### 1. Live Validator Terminal Output (`python validate_sensor_data.py`)
![Terminal Validation Output](screenshots/01_terminal_validation.png)

### 2. Validation Test Matrix (`validation_results.csv`)
![Validation Test Matrix](screenshots/02_test_matrix.png)

### 3. 24 Simulated Sensor Readings — Breakdown & Sample
![Data Summary and Breakdown](screenshots/03_data_summary.png)

### 4. Interface Contract & Validation Rules (`interface_spec.md`)
![Interface Contract and Rules](screenshots/04_interface_contract.png)
