import os

#The analytic part uses matplotlib and pandas to create student performance graph.

try:
    import matplotlib.pyplot as plt
    import pandas as pd
    ANALYTICS_AVAILABLE = True
except ImportError:
    ANALYTICS_AVAILABLE = False

from file_handler import load_users, load_grades, load_eca, SUBJECTS


def analytics_menu():
    if not ANALYTICS_AVAILABLE:
        print("\n  Analytics unavailable. Run: pip install matplotlib pandas")
        return

    while True:
        print(f"\n{'─'*40}")
        print("  ANALYTICS DASHBOARD")
        print("─"*40)
        print("  1. Grade trends (bar chart)")
        print("  2. ECA vs academic performance")
        print("  3. Performance alerts")
        print("  4. Back")
        print("─"*40)

        choice = input("  Choice: ").strip()

        if choice == "1":
            plot_grade_trends()
        elif choice == "2":
            plot_eca_impact()
        elif choice == "3":
            performance_alerts()
        elif choice == "4":
            break
        else:
            print("  Invalid choice.")


def _build_dataframe():

    users = load_users()
    grades = load_grades()
    eca = load_eca()

    rows = []
    for uid, data in users.items():
        if data["role"] != "student":
            continue
        row = {
            "uid":      uid,
            "name":     data["name"],
            "eca_count": len(eca.get(uid, [])),
        }
        g = grades.get(uid, {s: 0 for s in SUBJECTS})
        for s in SUBJECTS:
            row[s] = g.get(s, 0)
        row["average"] = round(sum(g.get(s, 0)
                               for s in SUBJECTS) / len(SUBJECTS), 2)
        rows.append(row)

    return pd.DataFrame(rows)


def plot_grade_trends():
    df = _build_dataframe()
    if df.empty:
        print("  No student data.")
        return

    fig, ax = plt.subplots(figsize=(10, 5))
    x = range(len(SUBJECTS))
    width = 0.8 / max(len(df), 1)

    for i, (_, row) in enumerate(df.iterrows()):
        scores = [row[s] for s in SUBJECTS]
        offset = [xi + i * width for xi in x]
        ax.bar(offset, scores, width=width, label=row["name"])

    ax.set_xticks([xi + width * len(df) / 2 for xi in x])
    ax.set_xticklabels(SUBJECTS)
    ax.set_ylabel("Score")
    ax.set_title("Grade by Student")
    ax.set_ylim(0, 110)
    ax.legend()
    plt.tight_layout()
    plt.show()


def plot_eca_impact():
    df = _build_dataframe()
    if df.empty:
        print("  No student data.")
        return

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(df["eca_count"], df["average"], s=80, color="#4C78A8")

    for _, row in df.iterrows():
        ax.annotate(row["name"], (row["eca_count"], row["average"]),
                    textcoords="offset points", xytext=(5, 5), fontsize=8)

    ax.set_xlabel("Number of ECA activities")
    ax.set_ylabel("Average grade")
    ax.set_title("ECA Involvement vs Academic Performance")
    plt.tight_layout()
    plt.show()


def performance_alerts(threshold: int = 50):
    df = _build_dataframe()
    if df.empty:
        print("  No student data.")
        return

    at_risk = df[df["average"] < threshold]

    print(f"\n  Students below {threshold} average:")
    if at_risk.empty:
        print("  None — all students are above threshold.")
        return

    for _, row in at_risk.iterrows():
        print(
            f"\n    {row['name']} (ID: {row['uid']}) — Average: {row['average']}")
        weak = [s for s in SUBJECTS if row[s] < threshold]
        if weak:
            print(f"    Weak subjects: {', '.join(weak)}")
        print(
            f"    Suggestion: Arrange tutoring for {', '.join(weak) or 'all subjects'}.")
