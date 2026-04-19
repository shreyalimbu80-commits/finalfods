from file_handler import load_users, load_passwords
from models import User, Student, Admin


def login():


    passwords = load_passwords()
    users = load_users()

    for attempt in range(1, 4):
        # The system allows upto 3 login attempts.
        print(f"\n--- Login (Attempt {attempt}/3) ---")
        username = input("Username: ").strip()
        password = input("Password: ").strip()

        # Validate credentials part.
        if username not in passwords:
            print("  ✗  Username not found.")
            continue
        if passwords[username] != password:
            print("  ✗  Incorrect password.")
            continue

        # This section looks for matching records.
        matched_uid = None
        for uid, data in users.items():
            if data["username"] == username:
                matched_uid = uid
                break

        if matched_uid is None:
            print("  ✗  User record missing. Contact admin.")
            continue

        user_data = users[matched_uid]
        print(f"\n  ✓  Welcome, {user_data['name']}!")

        # Returns the selected role.
        if user_data["role"] == "admin":
            return Admin(matched_uid, username, user_data["name"])
        else:
            from file_handler import load_grades, load_eca
            grades = load_grades().get(matched_uid, {})
            eca = load_eca().get(matched_uid, [])
            return Student(matched_uid, username, user_data["name"], grades, eca)

    print("\n  ✗  Too many failed attempts. Exiting.")
    return None
