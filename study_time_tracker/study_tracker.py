"""
Study Time Tracker
A menu-driven one-week study tracker using CSV, NumPy, Pandas and Matplotlib.

Install dependencies:
    python -m pip install numpy pandas matplotlib

Run:
    python study_tracker.py
"""
import csv
import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

CSV_FILE = "study_log.csv"
FIELDS = ["day", "subject", "minutes"]
DAY_NAMES = {
    1: "Monday", 2: "Tuesday", 3: "Wednesday", 4: "Thursday",
    5: "Friday", 6: "Saturday", 7: "Sunday"
}


class StudySession:
    """Represents one study session."""
    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes

    def to_row(self):
        return [self.day, self.subject, self.minutes]


def ensure_csv():
    """Create the CSV with a header if it does not exist."""
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            csv.writer(file).writerow(FIELDS)
        print(f"'{CSV_FILE}' was missing, so a new empty file was created.")


def load_sessions():
    """Read saved sessions; report missing or malformed files clearly."""
    if not os.path.exists(CSV_FILE):
        raise FileNotFoundError(
            f"'{CSV_FILE}' was not found. Place it beside this Python file."
        )
    try:
        df = pd.read_csv(CSV_FILE)
        if not all(field in df.columns for field in FIELDS):
            raise ValueError("CSV must contain day, subject and minutes columns.")
        if df.empty:
            return df
        df["day"] = pd.to_numeric(df["day"], errors="raise").astype(int)
        df["minutes"] = pd.to_numeric(df["minutes"], errors="raise").astype(int)
        if not df["day"].between(1, 7).all() or (df["minutes"] <= 0).any():
            raise ValueError("CSV contains an invalid day or non-positive minutes value.")
        return df[FIELDS]
    except (pd.errors.ParserError, UnicodeDecodeError, ValueError, TypeError) as error:
        raise ValueError(f"Could not read valid study records: {error}") from error


def add_session():
    """Validate and append one new study session."""
    try:
        day = int(input("Enter day (1=Monday ... 7=Sunday): ").strip())
        if day not in DAY_NAMES:
            print("Invalid day. Enter a whole number from 1 to 7.")
            return

        subject = input("Enter subject: ").strip()
        if not subject:
            print("Subject cannot be empty.")
            return

        minutes_text = input("Enter minutes studied (positive whole number): ").strip()
        minutes = int(minutes_text)
        if minutes <= 0:
            print("Invalid minutes. Enter a positive whole number.")
            return

        session = StudySession(day, subject, minutes)
        file_exists = os.path.exists(CSV_FILE)
        with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if not file_exists or os.path.getsize(CSV_FILE) == 0:
                writer.writerow(FIELDS)
            writer.writerow(session.to_row())
        print("Study session saved successfully.")
    except ValueError:
        print("Invalid input. Day and minutes must be whole numbers; minutes must be positive.")
    except OSError as error:
        print(f"File error while saving session: {error}")


def view_sessions():
    """Display all records currently saved in the CSV."""
    try:
        df = load_sessions()
        if df.empty:
            print("No study sessions saved yet.")
            return
        display = df.copy()
        display["day"] = display["day"].map(lambda value: DAY_NAMES[value])
        print("\nSaved study sessions:")
        print(display.to_string(index=False))
    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"Error: {error}")


def show_summary():
    """Use NumPy and Pandas to calculate and group study time."""
    try:
        df = load_sessions()
        if df.empty:
            print("No records available for analysis.")
            return

        minutes_array = np.array(df["minutes"], dtype=int)
        print("\nSTUDY TIME SUMMARY")
        print(f"Total study time: {np.sum(minutes_array)} minutes")
        print(f"Average per session: {np.mean(minutes_array):.2f} minutes")
        print(f"Longest session: {np.max(minutes_array)} minutes")

        by_subject = df.groupby("subject")["minutes"].sum().sort_values(ascending=False)
        by_day = df.groupby("day")["minutes"].sum().reindex(range(1, 8), fill_value=0)
        print("\nTotal minutes by subject:")
        print(by_subject.to_string())
        print("\nTotal minutes by day:")
        day_summary = by_day.rename(index=DAY_NAMES)
        print(day_summary.to_string())
    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"Analysis error: {error}")


def display_charts():
    """Create a subject bar chart and a day-ordered line chart."""
    try:
        df = load_sessions()
        if df.empty:
            print("No records available to plot.")
            return

        subject_totals = df.groupby("subject")["minutes"].sum().sort_index()
        day_totals = df.groupby("day")["minutes"].sum().reindex(range(1, 8), fill_value=0)

        plt.figure(figsize=(8, 5))
        subject_totals.plot(kind="bar")
        plt.title("Total Study Time by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Total Minutes Studied")
        plt.xticks(rotation=0)
        plt.tight_layout()
        plt.savefig("subject_study_chart.png", dpi=150)
        plt.show()
        plt.close()

        plt.figure(figsize=(8, 5))
        plt.plot(
            [DAY_NAMES[day] for day in day_totals.index],
            day_totals.values,
            marker="o"
        )
        plt.title("Total Study Time by Day")
        plt.xlabel("Day of the Week")
        plt.ylabel("Total Minutes Studied")
        plt.tight_layout()
        plt.savefig("daily_study_chart.png", dpi=150)
        plt.show()
        plt.close()

        print("Charts saved as subject_study_chart.png and daily_study_chart.png.")
    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"Chart error: {error}")


def main():
    """Main menu loop."""
    ensure_csv()
    while True:
        print("\n========== STUDY TIME TRACKER ==========")
        print("1. Add a study session")
        print("2. View saved sessions")
        print("3. Show study summary")
        print("4. Display charts")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()
        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            display_charts()
        elif choice == "5":
            print("Thank you for using Study Time Tracker. Goodbye!")
            break
        else:
            print("Invalid menu choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
