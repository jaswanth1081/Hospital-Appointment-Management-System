from database import initialize_database
from patient import register_patient
from doctor import register_doctor, view_doctors, search_doctors
from appointment import book_appointment, view_appointments, cancel_appointment, update_appointment_status, patient_history
from reports import hospital_reports


def show_menu():
    print("\n" + "=" * 48)
    print("       HOSPITAL APPOINTMENT MANAGEMENT")
    print("=" * 48)
    options = [
        "Register Patient", "Register Doctor", "View Doctors",
        "Search Doctor", "Book Appointment", "View Appointments",
        "Cancel Appointment", "Update Appointment Status",
        "Patient Appointment History", "Hospital Reports", "Exit"
    ]
    for number, option in enumerate(options, start=1):
        print(f"{number:2}. {option}")
    print("=" * 48)


def main():
    initialize_database()
    actions = {
        "1": register_patient,
        "2": register_doctor,
        "3": view_doctors,
        "4": search_doctors,
        "5": book_appointment,
        "6": view_appointments,
        "7": cancel_appointment,
        "8": update_appointment_status,
        "9": patient_history,
        "10": hospital_reports,
    }

    print("Welcome! Hospital database is ready.")
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()
        if choice == "11":
            print("Thank you for using the system.")
            break
        action = actions.get(choice)
        if action:
            try:
                action()
            except (ValueError, TypeError) as error:
                print(f"Input error: {error}")
            except Exception as error:
                print(f"An unexpected error occurred: {error}")
        else:
            print("Invalid choice. Please select 1 to 11.")


if __name__ == "__main__":
    main()
