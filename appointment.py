from datetime import datetime, date
from database import get_connection


DATE_FORMAT = "%Y-%m-%d"
TIME_FORMAT = "%H:%M"


def _validated_datetime():
    appointment_date = input("Appointment date (YYYY-MM-DD): ").strip()
    appointment_time = input("Appointment time (HH:MM, 24-hour): ").strip()

    try:
        selected_date = datetime.strptime(appointment_date, DATE_FORMAT).date()
        datetime.strptime(appointment_time, TIME_FORMAT)
    except ValueError:
        raise ValueError("Use date YYYY-MM-DD and time HH:MM.")

    if selected_date < date.today():
        raise ValueError("Appointments cannot be booked in the past.")
    return appointment_date, appointment_time


def book_appointment():
    print("\n--- Book Appointment ---")
    patient_id = int(input("Patient ID: "))
    doctor_id = int(input("Doctor ID: "))
    appointment_date, appointment_time = _validated_datetime()
    reason = input("Reason for appointment: ").strip()
    if not reason:
        raise ValueError("Appointment reason cannot be empty.")

    with get_connection() as connection:
        patient = connection.execute(
            "SELECT patient_id FROM patients WHERE patient_id = ?", (patient_id,)
        ).fetchone()
        doctor = connection.execute(
            "SELECT doctor_id FROM doctors WHERE doctor_id = ?", (doctor_id,)
        ).fetchone()

        if not patient:
            print("Patient ID not found.")
            return
        if not doctor:
            print("Doctor ID not found.")
            return

        cursor = connection.execute(
            """INSERT INTO appointments
               (patient_id, doctor_id, appointment_date, appointment_time, reason)
               VALUES (?, ?, ?, ?, ?)""",
            (patient_id, doctor_id, appointment_date, appointment_time, reason)
        )
        print(f"Appointment booked. Appointment ID: {cursor.lastrowid}")


def view_appointments():
    with get_connection() as connection:
        rows = connection.execute("""
            SELECT a.appointment_id, p.name AS patient, d.name AS doctor,
                   a.appointment_date, a.appointment_time, a.reason, a.status
            FROM appointments a
            JOIN patients p ON p.patient_id = a.patient_id
            JOIN doctors d ON d.doctor_id = a.doctor_id
            ORDER BY a.appointment_date, a.appointment_time
        """).fetchall()

    if not rows:
        print("No appointments found.")
        return

    print("\n--- Appointment List ---")
    for row in rows:
        print(f"#{row['appointment_id']} | Patient: {row['patient']} | "
              f"Doctor: Dr. {row['doctor']} | {row['appointment_date']} "
              f"{row['appointment_time']} | {row['status']} | {row['reason']}")


def cancel_appointment():
    appointment_id = int(input("Appointment ID to cancel: "))
    with get_connection() as connection:
        cursor = connection.execute(
            """UPDATE appointments SET status = 'Cancelled'
               WHERE appointment_id = ? AND status != 'Cancelled'""",
            (appointment_id,)
        )
        print("Appointment cancelled." if cursor.rowcount else
              "Appointment not found or already cancelled.")


def update_appointment_status():
    appointment_id = int(input("Appointment ID: "))
    print("Allowed statuses: Confirmed, Completed, Cancelled")
    status = input("New status: ").strip().title()
    if status not in {"Confirmed", "Completed", "Cancelled"}:
        raise ValueError("Invalid status.")

    with get_connection() as connection:
        cursor = connection.execute(
            "UPDATE appointments SET status = ? WHERE appointment_id = ?",
            (status, appointment_id)
        )
        print("Appointment status updated." if cursor.rowcount else
              "Appointment ID not found.")


def patient_history():
    patient_id = int(input("Patient ID: "))
    with get_connection() as connection:
        rows = connection.execute("""
            SELECT a.appointment_id, d.name AS doctor, d.specialization,
                   a.appointment_date, a.appointment_time, a.status, a.reason
            FROM appointments a
            JOIN doctors d ON d.doctor_id = a.doctor_id
            WHERE a.patient_id = ?
            ORDER BY a.appointment_date DESC, a.appointment_time DESC
        """, (patient_id,)).fetchall()

    if not rows:
        print("No appointment history found for this patient.")
        return

    for row in rows:
        print(f"#{row['appointment_id']} | Dr. {row['doctor']} "
              f"({row['specialization']}) | {row['appointment_date']} "
              f"{row['appointment_time']} | {row['status']} | {row['reason']}")
