# Hospital Appointment Management System

An intermediate-level, menu-driven Python project for managing hospital patients,
doctors and appointments. It uses only Python's standard library and SQLite.

## Features

- Register patients and doctors
- List and search doctors by name or specialization
- Book appointments with date/time validation
- Prevent duplicate bookings for the same doctor, date and time
- View all appointments
- Cancel appointments and update appointment status
- View a patient's appointment history
- Generate hospital summary reports

## Requirements

- Python 3.9 or newer
- No third-party packages required

## Run

Open a terminal in this folder and execute:

```bash
python main.py
```

The `hospital.db` SQLite database is created automatically on first run.

## Suggested test flow

1. Register a patient and note the Patient ID.
2. Register a doctor and note the Doctor ID.
3. View doctors.
4. Book an appointment using those IDs and a future date.
5. View appointments and update its status.
6. View patient history and hospital reports.
7. Try booking the same doctor at the same date/time again; the database rejects duplicates.

## Project structure

- `main.py` — application menu and program entry point
- `database.py` — SQLite connection and table initialization
- `patient.py` — patient registration and lookup
- `doctor.py` — doctor registration, listing and search
- `appointment.py` — appointment booking and management
- `reports.py` — hospital summary reports

## Notes

This is an educational project, not a production medical records system. It does not
store clinical records or provide medical advice. For a real deployment, add role-based
authentication, audit logging, backups, privacy controls and stronger validation.
