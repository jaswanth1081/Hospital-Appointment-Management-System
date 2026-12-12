from database import get_connection


def hospital_reports():
    with get_connection() as connection:
        patient_count = connection.execute(
            "SELECT COUNT(*) FROM patients"
        ).fetchone()[0]
        doctor_count = connection.execute(
            "SELECT COUNT(*) FROM doctors"
        ).fetchone()[0]
        appointment_count = connection.execute(
            "SELECT COUNT(*) FROM appointments"
        ).fetchone()[0]
        status_rows = connection.execute(
            "SELECT status, COUNT(*) AS total FROM appointments GROUP BY status"
        ).fetchall()
        popular_doctors = connection.execute("""
            SELECT d.name, d.specialization, COUNT(a.appointment_id) AS total
            FROM doctors d
            LEFT JOIN appointments a ON a.doctor_id = d.doctor_id
            GROUP BY d.doctor_id
            ORDER BY total DESC, d.name
            LIMIT 5
        """).fetchall()

    print("\n--- Hospital Summary Report ---")
    print(f"Total patients:     {patient_count}")
    print(f"Total doctors:      {doctor_count}")
    print(f"Total appointments: {appointment_count}")
    print("\nAppointments by status:")
    if status_rows:
        for row in status_rows:
            print(f"  {row['status']}: {row['total']}")
    else:
        print("  No appointment records.")

    print("\nTop 5 doctors by appointment count:")
    for doctor in popular_doctors:
        print(f"  Dr. {doctor['name']} ({doctor['specialization']}): {doctor['total']}")
