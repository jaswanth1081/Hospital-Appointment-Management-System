from database import get_connection


def register_doctor():
    print("\n--- Doctor Registration ---")
    name = input("Doctor name: ").strip()
    specialization = input("Specialization (e.g. Cardiology): ").strip()
    phone = input("Phone number: ").strip()
    fee = float(input("Consultation fee: "))

    if not all((name, specialization, phone)):
        raise ValueError("Name, specialization and phone are required.")
    if fee < 0:
        raise ValueError("Fee cannot be negative.")

    with get_connection() as connection:
        cursor = connection.execute(
            """INSERT INTO doctors (name, specialization, phone, consultation_fee)
               VALUES (?, ?, ?, ?)""",
            (name, specialization, phone, fee)
        )
        print(f"Doctor registered. Doctor ID: {cursor.lastrowid}")


def view_doctors():
    with get_connection() as connection:
        doctors = connection.execute("SELECT * FROM doctors ORDER BY name").fetchall()

    if not doctors:
        print("No doctors registered yet.")
        return

    print("\n--- Doctor Directory ---")
    print(f"{'ID':<5} {'Name':<22} {'Specialization':<20} {'Fee':>10}")
    print("-" * 62)
    for doctor in doctors:
        print(f"{doctor['doctor_id']:<5} {doctor['name']:<22} "
              f"{doctor['specialization']:<20} {doctor['consultation_fee']:>10.2f}")


def search_doctors():
    keyword = input("Enter doctor name or specialization: ").strip()
    with get_connection() as connection:
        doctors = connection.execute(
            """SELECT * FROM doctors
               WHERE name LIKE ? OR specialization LIKE ?
               ORDER BY name""",
            (f"%{keyword}%", f"%{keyword}%")
        ).fetchall()

    if not doctors:
        print("No matching doctors found.")
        return

    for doctor in doctors:
        print(f"ID: {doctor['doctor_id']} | Dr. {doctor['name']} | "
              f"{doctor['specialization']} | Fee: {doctor['consultation_fee']:.2f}")
