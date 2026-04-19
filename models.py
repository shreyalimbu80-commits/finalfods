from file_handler import SUBJECTS


class User:

    def __init__(self, user_id: str, username: str, name: str, role: str):
        self.user_id  = user_id
        self.username = username
        self.name     = name
        self.role     = role   # admin or student choose 

    def __str__(self):
        return f"[{self.role.upper()}] {self.name} (ID: {self.user_id})"

    def get_role(self) -> str:
        return self.role


class Student(User):
    # Extends User with academic and ECA data.

    def __init__(self, user_id, username, name, grades: dict = None, eca: list = None):
        super().__init__(user_id, username, name, role="student")
        self.grades = grades or {s: 0 for s in SUBJECTS}
        self.eca    = eca or []

    def average_grade(self):
        if not self.grades:
            return 0.0
        return round(sum(self.grades.values()) / len(self.grades), 2)

    def display_profile(self):
        print(f"\n{'='*40}")
        print(f"  Name    : {self.name}")
        print(f"  ID      : {self.user_id}")
        print(f"  Username: {self.username}")
        print(f"\n  Grades:")
        for subject, mark in self.grades.items():
            bar = "█" * (mark // 10) + "░" * (10 - mark // 10)
            print(f"    {subject:<10} {bar} {mark}/100")
        print(f"\n  Average : {self.average_grade()}")
        print(f"\n  ECA     : {', '.join(self.eca) if self.eca else 'None'}")
        print(f"{'='*40}\n")


class Admin(User):
    """Admin user — no extra data, but different menu access."""

    def __init__(self, user_id, username, name):
        super().__init__(user_id, username, name, role="admin")