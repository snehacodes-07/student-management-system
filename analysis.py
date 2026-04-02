import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

def load_data():
    conn = sqlite3.connect("students.db")
    df = pd.read_sql_query("SELECT * FROM students", conn)
    conn.close()
    return df


# 🔹 Basic Analysis
def basic_analysis():
    df = load_data()

    print("\n--- ANALYSIS ---")
    print("Total Students:", len(df))
    print("Average Marks:", df["marks"].mean())

    topper = df.loc[df["marks"].idxmax()]
    print("\nTopper:")
    print(topper)

    print("\nFailed Students:")
    print(df[df["marks"] < 40])


# 🔹 Grade Distribution
def grade_distribution():
    df = load_data()

    def get_grade(marks):
        if marks >= 90:
            return "A+"
        elif marks >= 75:
            return "A"
        elif marks >= 60:
            return "B"
        elif marks >= 40:
            return "C"
        else:
            return "Fail"

    df["Grade"] = df["marks"].apply(get_grade)

    print("\nGrade Distribution:")
    print(df["Grade"].value_counts())


# 🔹 Graph: Marks
def marks_graph():
    df = load_data()

    df["marks"].plot(kind="bar")
    plt.title("Student Marks")
    plt.xlabel("Students")
    plt.ylabel("Marks")
    plt.show()


# 🔹 Graph: Pass vs Fail
def pass_fail_chart():
    df = load_data()

    pass_count = len(df[df["marks"] >= 40])
    fail_count = len(df[df["marks"] < 40])

    plt.pie([pass_count, fail_count], labels=["Pass", "Fail"], autopct="%1.1f%%")
    plt.title("Pass vs Fail")
    plt.show()