from database import get_connection


def register_patient():
    print("\n--- Patient Registration ---")
    name = input("Patient name: ").strip()
    if not name:
        raise ValueError("Name cannot be empty.")

    age = int(input("Age: "))
    if not 0 <= age <= 120:
        raise ValueError("Age must be between 0 and 120.")

    gender = input("Gender: ").strip()
    phone = input("Phone number: ").strip()
    if not phone:
        raise ValueError("Phone number cannot be empty.")

    with get_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO patients (name, age, gender, phone) VALUES (?, ?, ?, ?)",
            (name, age, gender, phone)
        )
        print(f"Patient registered. Patient ID: {cursor.lastrowid}")


def get_patient(patient_id):
    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM patients WHERE patient_id = ?", (patient_id,)
        ).fetchone()
