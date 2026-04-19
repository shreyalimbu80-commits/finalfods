from file_handler import (
    load_users, save_users, load_passwords, save_passwords,
    load_grades, save_grades, load_eca, save_eca,
    get_next_user_id, SUBJECTS
)
from models import Admin

def admin_menu(admin: Admin):

    while True:
        print(f"\n{'─'*40}")
        print("  ADMIN MENU")
        print("─"*40)
        print("  1. Add new user")
        print("  2. View all students")
        print("  3. Update student record")
        print("  4. Delete student")
        print("  5. View insights")
        print("  6. Analytics dashboard")
        print("  7. Logout")
        print("─"*40)

        choice = input("  Choice: ").strip()

        if choice == "1":       # select the option from this section.
            add_user()
        elif choice == "2":
            view_all_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            view_insights()
        elif choice == "6":
            from analytics import analytics_menu
            analytics_menu()
        elif choice == "7":
            print("\n  Logged out.\n")
            break
        else:
            print("  Invalid choice, try again.")


#  place to add users. 

def add_user():
    users = load_users()
    passwords = load_passwords()

    print("\n-- Add New User --")
    name = input("  Full name   : ").strip()
    role = input("  Role (admin/student): ").strip().lower()

    if role not in ("admin", "student"):
        print("  Invalid role.")
        return

    username = input("  Username    : ").strip()
    if username in passwords:
        print("  Username already exists.")
        return

    password = input("  Password    : ").strip()
    uid = get_next_user_id(users)

    users[uid] = {"username": username, "name": name, "role": role}
    passwords[username] = password

    save_users(users)
    save_passwords(passwords)

    # If student blank grade and ECA record exists.
    if role == "student":
        grades = load_grades()
        eca = load_eca()
        grades[uid] = {s: 0 for s in SUBJECTS}
        eca[uid] = []
        save_grades(grades)
        save_eca(eca)

    print(f"  ✓  User created with ID: {uid}")


#  View all students.

def view_all_students():
    users = load_users()
    grades = load_grades()
    eca = load_eca()

    students = {uid: d for uid, d in users.items() if d["role"] == "student"}

    if not students:
        print("\n  No students found.")
        return

    print(f"\n{'─'*60}")
    print(f"  {'ID':<8} {'Name':<20} {'Avg Grade':<12} {'ECA Count'}")
    print(f"{'─'*60}")

    for uid, data in students.items():
        avg = 0
        if uid in grades:
            avg = round(sum(grades[uid].values()) / len(grades[uid]), 1)
        eca_count = len(eca.get(uid, []))
        print(f"  {uid:<8} {data['name']:<20} {avg:<12} {eca_count}")

    print(f"{'─'*60}\n")


#   Update student info.

def update_student():
    users = load_users()
    grades = load_grades()
    eca = load_eca()

    uid = input("\n  Enter student ID to update: ").strip().upper()

    if uid not in users or users[uid]["role"] != "student":
        print("  Student not found.")
        return

    print(f"\n  Updating: {users[uid]['name']}")
    print("  1. Update name")
    print("  2. Update grades")
    print("  3. Update ECA")

    sub = input("  Choice: ").strip()

    if sub == "1":
        new_name = input("  New name: ").strip()
        users[uid]["name"] = new_name
        save_users(users)
        print("  ✓  Name updated.")

    elif sub == "2":
        print("  Enter marks for each subject (0–100):")
        for subject in SUBJECTS:
            while True:
                try:
                    mark = int(input(f"    {subject}: "))
                    if 0 <= mark <= 100:
                        grades.setdefault(uid, {})[subject] = mark
                        break
                    print("    Must be 0–100.")
                except ValueError:
                    print("    Enter a number.")
        save_grades(grades)
        print("  ✓  Grades updated.")

    elif sub == "3":
        raw = input("  Activities (comma-separated): ").strip()
        eca[uid] = [a.strip() for a in raw.split(",") if a.strip()]
        save_eca(eca)
        print("  ✓  ECA updated.")

    else:
        print("  Invalid choice.")


#    Delete student 

def delete_student():
    users = load_users()
    passwords = load_passwords()
    grades = load_grades()
    eca = load_eca()

    uid = input("\n  Enter student ID to delete: ").strip().upper()

    if uid not in users or users[uid]["role"] != "student":
        print("  Student not found.")
        return

    confirm = input(
        f"  Delete {users[uid]['name']}? (yes/no): ").strip().lower()
    if confirm != "yes":
        print("  Cancelled.")
        return

    username = users[uid]["username"]
    del users[uid]
    passwords.pop(username, None)
    grades.pop(uid, None)
    eca.pop(uid, None)

    save_users(users)
    save_passwords(passwords)
    save_grades(grades)
    save_eca(eca)

    print(f"  ✓  Student {uid} deleted.")


#   Insights part

def view_insights():
    users = load_users()
    grades = load_grades()
    eca = load_eca()

    students = {uid: d for uid, d in users.items() if d["role"] == "student"}

    if not students:
        print("\n  No student data available.")
        return

    print(f"\n{'─'*50}")
    print("  INSIGHTS")
    print(f"{'─'*50}")

    subject_totals = {s: [] for s in SUBJECTS}
    for uid in students:
        if uid in grades:
            for s in SUBJECTS:
                subject_totals[s].append(grades[uid].get(s, 0))

    print("\n  Average grade per subject:")
    for s, scores in subject_totals.items():
        if scores:
            avg = round(sum(scores) / len(scores), 1)
            filled = int(avg // 10)
            bar = "[" + "#" * filled + "-" * (10 - filled) + "]"
            print(f"    {s:<12} {bar}  {avg}")

    eca_counts = {uid: len(eca.get(uid, [])) for uid in students}
    if eca_counts:
        top_uid = max(eca_counts, key=eca_counts.get)
        top_count = eca_counts[top_uid]
        print(f"\n  Most active ECA student:")
        print(f"    {students[top_uid]['name']} — {top_count} activities")

    all_avgs = []
    for uid in students:
        if uid in grades and grades[uid]:
            all_avgs.append(sum(grades[uid].values()) / len(grades[uid]))

    if all_avgs:
        class_avg = round(sum(all_avgs) / len(all_avgs), 2)
        print(f"\n  Class average: {class_avg}/100")

    print(f"{'─'*50}\n")
