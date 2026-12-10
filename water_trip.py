# Hostel Water Trip Dashboard (simple version)
# Based on Unit I Observation 10: students leave the ground/gym to find drinking water


# ---------- Part 1: Trip estimator ----------
def water_trip(D, S, F, L, W):
    # D = distance one way (m), S = speed (m/min), F = fill time (min)
    # L = minutes left in session, W = students already waiting
    if S <= 0 or D < 0 or F < 0 or L < 0 or W < 0:
        return "Invalid input.", None

    R = 2 * D / S + (W + 1) * F      # time away in minutes

    if R >= L:
        return "Will NOT return before the session ends.", R
    else:
        return "Will return before the session ends.", R


def run_estimator():
    print("\n--- Trip estimator ---")
    D = float(input("Distance to water point, one way (m): "))
    S = float(input("Walking speed (m/min): "))
    F = float(input("Minutes to fill one bottle: "))
    L = float(input("Minutes of session remaining: "))
    W = int(input("Students already waiting: "))

    message, minutes = water_trip(D, S, F, L, W)

    if minutes is None:
        print("Time away: n/a")
    else:
        print("Time away:", round(minutes, 1), "minutes")
    print(message)


# ---------- Part 2: Trip log ----------
# each trip is a list: [date, place, students_left, minutes_away]
trips = [
    ["2026-11-06", "Football turf", 4, 10],
    ["2026-11-09", "Volleyball court", 3, 9],
    ["2026-11-11", "Gym entrance", 2, 7],
]


def show_log():
    print("\n--- Trip log ---")
    if len(trips) == 0:
        print("No trips yet.")
        return

    print("No.  Date        Place              Students  Minutes")
    number = 1
    for t in trips:
        print(number, "   ", t[0], " ", t[1].ljust(17), t[2], "      ", t[3])
        number = number + 1


def add_trip():
    print("\n--- Add a trip ---")
    date = input("Date (YYYY-MM-DD): ")
    place = input("Place: ")
    students = int(input("Students who left: "))
    minutes = float(input("Minutes away: "))
    trips.append([date, place, students, minutes])
    print("Trip added.")


def show_summary():
    print("\n--- Summary ---")
    if len(trips) == 0:
        print("No trips recorded.")
        return

    total_minutes = 0
    student_minutes = 0
    for t in trips:
        total_minutes = total_minutes + t[3]
        student_minutes = student_minutes + t[2] * t[3]

    print("Trips recorded:", len(trips))
    print("Average minutes away:", round(total_minutes / len(trips), 1))
    print("Total student-minutes lost:", int(student_minutes))

    # average minutes away for each place
    print("\nAverage minutes away by place:")
    places = []
    for t in trips:
        if t[1] not in places:
            places.append(t[1])

    for p in places:
        total = 0
        count = 0
        for t in trips:
            if t[1] == p:
                total = total + t[3]
                count = count + 1
        average = total / count
        print(p.ljust(18), "#" * int(average), round(average, 1))


# ---------- Main menu ----------
print("=== Hostel Sports Ground & Gym: Water Trip Dashboard ===")

while True:
    print("\n1. Trip estimator")
    print("2. Show trip log")
    print("3. Add a trip")
    print("4. Show summary")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        run_estimator()
    elif choice == "2":
        show_log()
    elif choice == "3":
        add_trip()
    elif choice == "4":
        show_summary()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Please enter a number from 1 to 5.")
