from file_handler import load_grades, load_eca, save_eca, load_users, save_users, load_passwords, save_passwords
from models import Student


def student_menu(student):
    #  Main loop for the student role
    while True:
        print(f"\n{'─'*40}")
        print(f"  STUDENT MENU  — {student.name}")
        print("─"*40)
        print("  1. View my profile")
        print("  2. Update my name")
        print("  3. Update my ECA")
        print("  4. Change password")
        print("  5. Logout")
        print("─"*40)

        choice = input("  Choice: ").strip()

        if choice == "1":
            # Refresh data from file before displaying
            grades = load_grades().get(student.user_id, {})
            eca    = load_eca().get(student.user_id, [])
            student.grades = grades
            student.eca    = eca
            student.display_profile()

        elif choice == "2":
            new_name = input("\n  New name: ").strip()
            if new_name:
                users = load_users()
                if student.user_id in users:
                    users[student.user_id]["name"] = new_name
                    from file_handler import save_users
                    save_users(users)
                    student.name = new_name
                    print("  ✓  Name updated.")

        elif choice == "3":
            print(f"\n  Current ECA: {', '.join(student.eca) if student.eca else 'None'}")
            raw = input("  New activities (comma-separated): ").strip()
            eca_all = load_eca()
            eca_all[student.user_id] = [a.strip() for a in raw.split(",") if a.strip()]
            save_eca(eca_all)
            student.eca = eca_all[student.user_id]
            print("  ✓  ECA updated.")

        elif choice == "4":
            passwords = load_passwords()
            old_pwd   = input("\n  Current password: ").strip()
            if passwords.get(student.username) != old_pwd:
                print("  ✗  Incorrect current password.")
                continue
            new_pwd = input("  New password    : ").strip()
            confirm = input("  Confirm password: ").strip()
            if new_pwd != confirm:
                print("  ✗  Passwords do not match.")
                continue
            passwords[student.username] = new_pwd
            save_passwords(passwords)
            print("  ✓  Password changed.")

        elif choice == "5":
            print("\n  Logged out.\n")
            break

        else:
            print("  Invalid choice.")