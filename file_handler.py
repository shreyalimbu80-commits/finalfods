import os

#  File paths
USERS_FILE = "users.txt"
GRADES_FILE = "grades.txt"
ECA_FILE = "eca.txt"
PASSWORDS_FILE = "passwords.txt"

SUBJECTS = ["Math", "Python", "English", "IT", "Multimedia"]


def _ensure_files():
    #Create data files if they don't exist yet.
    for path in [USERS_FILE, GRADES_FILE, ECA_FILE, PASSWORDS_FILE]:
        if not os.path.exists(path):
            open(path, "w").close()


#   Users part 

def load_users():
 # Returns user id , name , role. 
    _ensure_files()
    users = {}
    with open(USERS_FILE, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split("|")
            if len(parts) == 4:
                uid, username, name, role = parts
                users[uid] = {"username": username, "name": name, "role": role}
    return users


def save_users(users):

    with open(USERS_FILE, "w") as f:
        for uid, data in users.items():
            f.write(
                f"{uid}|{data['username']}|{data['name']}|{data['role']}\n")


def get_next_user_id(users):
    # Generate next sequential ID like U001, U002 .....
    if not users:
        return "U001"
    nums = [int(k[1:]) for k in users if k.startswith("U")]
    return f"U{max(nums) + 1:03d}"


#  Passwords

def load_passwords():
    # Return (username: password)
    _ensure_files()
    passwords = {}
    with open(PASSWORDS_FILE, "r") as f:
        for line in f:
            line = line.strip()
            if "|" in line:
                username, pwd = line.split("|", 1)
                passwords[username] = pwd
    return passwords


def save_passwords(passwords):
    with open(PASSWORDS_FILE, "w") as f:
        for username, pwd in passwords.items():
            f.write(f"{username}|{pwd}\n")


#   Grades part

def load_grades():

    _ensure_files()
    grades = {}
    with open(GRADES_FILE, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split("|")
            if len(parts) == 6:
                uid = parts[0]
                grades[uid] = {SUBJECTS[i]: int(
                    parts[i + 1]) for i in range(5)}
    return grades


def save_grades(grades):
    with open(GRADES_FILE, "w") as f:
        for uid, marks in grades.items():
            scores = "|".join(str(marks[s]) for s in SUBJECTS)
            f.write(f"{uid}|{scores}\n")


#    ECA part 

def load_eca():

    _ensure_files()
    eca = {}
    with open(ECA_FILE, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split("|", 1)
            if len(parts) == 2:
                uid, activities_str = parts
                eca[uid] = [a.strip()
                            for a in activities_str.split(",") if a.strip()]
    return eca


def save_eca(eca):
    with open(ECA_FILE, "w") as f:
        for uid, activities in eca.items():
            f.write(f"{uid}|{','.join(activities)}\n")
