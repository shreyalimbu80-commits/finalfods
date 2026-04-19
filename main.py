from auth import login
from admin import admin_menu
from student import student_menu
from models import Admin, Student


def main():
    print("\n" + "="*40)
    print("  STUDENT PROFILE MANAGEMENT SYSTEM")
    print("="*40)

    # Create a default admin on first run if no users exist
    _create_default_admin()

    while True:
        user = login()

        if user is None:
            break  # Too many failed attempts — exiting

        if isinstance(user, Admin):
            admin_menu(user)
        elif isinstance(user, Student):
            student_menu(user)

        # After logout, ask if want to login again (loop)
        again = input("\n  Login again? (yes/no): ").strip().lower()
        if again != "yes":
            print("\n  Goodbye!\n")
            break


def _create_default_admin():
# creates defult admin (admin, admin123)
    from file_handler import (
        load_users, save_users, load_passwords, save_passwords, get_next_user_id
    )
    users     = load_users()
    passwords = load_passwords()

    if any(d["role"] == "admin" for d in users.values()):
        return  # Admin already exists

    uid = get_next_user_id(users)
    users[uid]       = {"username": "admin", "name": "System Admin", "role": "admin"}
    passwords["admin"] = "admin123" #hard coded

    save_users(users)
    save_passwords(passwords)
    print("\n  [First run] Default admin created.")
    print("  Username: admin  |  Password: admin123")
    print("  Change this password after first login!\n")


if __name__ == "__main__":
    main()