# Hostel Water Trip Dashboard (Python + HTML layout)
# Run this file, answer the questions, and the dashboard opens in your browser.
# Based on Unit I Observation 10: students leave the ground/gym to find drinking water

import webbrowser
import html


# ---------- Part 1: Trip estimator (same logic as before) ----------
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


# ---------- Part 2: Trip log ----------
# each trip is a list: [date, place, students_left, minutes_away]
trips = [
    ["2026-11-06", "Football turf", 4, 10],
    ["2026-11-09", "Volleyball court", 3, 9],
    ["2026-11-11", "Gym entrance", 2, 7],
]

# ---------- Take inputs ----------
print("=== Hostel Sports Ground & Gym: Water Trip Dashboard ===")
print("\n--- Trip estimator ---")
D = float(input("Distance to water point, one way (m): "))
S = float(input("Walking speed (m/min): "))
F = float(input("Minutes to fill one bottle: "))
L = float(input("Minutes of session remaining: "))
W = int(input("Students already waiting: "))

while True:
    again = input("\nAdd a trip to the log? (y/n): ")
    if again != "y":
        break
    date = input("Date (YYYY-MM-DD): ")
    place = input("Place: ")
    students = int(input("Students who left: "))
    minutes = float(input("Minutes away: "))
    trips.append([date, place, students, minutes])

# ---------- Calculations ----------
message, time_away = water_trip(D, S, F, L, W)

if time_away is None:
    time_away_text = "n/a"
else:
    time_away_text = str(round(time_away, 1))

if "NOT" in message or "Invalid" in message:
    status_class = "bad"
else:
    status_class = "ok"

total_minutes = 0
student_minutes = 0
for t in trips:
    total_minutes = total_minutes + t[3]
    student_minutes = student_minutes + t[2] * t[3]

if len(trips) > 0:
    average = round(total_minutes / len(trips), 1)
else:
    average = "-"

# average minutes for each place
places = []
for t in trips:
    if t[1] not in places:
        places.append(t[1])

place_averages = []
for p in places:
    total = 0
    count = 0
    for t in trips:
        if t[1] == p:
            total = total + t[3]
            count = count + 1
    place_averages.append(total / count)

biggest = 1
for t in trips:
    if t[3] > biggest:
        biggest = t[3]

# ---------- Build the HTML pieces ----------
table_rows = ""
for t in trips:
    table_rows = table_rows + "<tr><td>" + html.escape(t[0]) + "</td><td>" + html.escape(t[1]) + \
        "</td><td>" + str(t[2]) + "</td><td>" + str(t[3]) + "</td></tr>\n"

place_bars = ""
i = 0
for p in places:
    width = place_averages[i] / biggest * 100
    place_bars = place_bars + '<div class="barrow"><div class="label">' + html.escape(p) + \
        '</div><div class="track"><div class="bar" style="width:' + str(round(width)) + '%"></div></div>' + \
        '<div class="val">' + str(round(place_averages[i], 1)) + '</div></div>\n'
    i = i + 1

# sort trips by date for the "over time" chart
sorted_trips = sorted(trips)
time_bars = ""
for t in sorted_trips:
    width = t[3] / biggest * 100
    time_bars = time_bars + '<div class="barrow"><div class="label">' + html.escape(t[0]) + \
        '</div><div class="track"><div class="bar blue" style="width:' + str(round(width)) + '%"></div></div>' + \
        '<div class="val">' + str(t[3]) + '</div></div>\n'

# ---------- The HTML layout (page design) ----------
page = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hostel Water Trip Dashboard</title>
<style>
:root{--ink:#0B2530;--deep:#0F3D4C;--teal:#1FA7A0;--bg:#F4FAFA;--tint:#EAF6F7;--line:#B9CDD2;--mute:#3E525B}
*{box-sizing:border-box}
body{margin:0;font-family:Arial,Helvetica,sans-serif;background:var(--bg);color:var(--ink)}
header{background:var(--deep);color:#fff;padding:22px 28px}
header h1{margin:0;font-size:26px}
header p{margin:6px 0 0;color:#D6EEF0;font-size:14px}
.wrap{display:grid;grid-template-columns:280px 1fr;gap:20px;padding:20px 28px;max-width:1200px;margin:0 auto}
@media(max-width:820px){.wrap{grid-template-columns:1fr;padding:16px}}
.card{background:#fff;border-radius:14px;padding:16px 18px;border:1px solid #DCEBED}
h2{margin:0 0 12px;font-size:16px;color:var(--deep)}
.main{display:flex;flex-direction:column;gap:20px;min-width:0}
.field{margin-top:10px;font-size:13px;color:var(--mute)}
.field b{display:block;font-size:18px;color:var(--ink);margin-top:2px}
.formula{margin-top:16px;font-size:13px;color:var(--mute)}
.row{display:grid;grid-template-columns:1fr 1fr;gap:16px}
@media(max-width:600px){.row{grid-template-columns:1fr}}
.metric{background:var(--tint);border-radius:12px;padding:14px 16px}
.metric .k{font-size:13px;color:var(--mute)}
.metric .v{font-size:32px;font-weight:700;color:var(--deep);margin-top:2px}
.status{border-radius:12px;padding:14px 16px;font-weight:700;display:flex;align-items:center;font-size:16px}
.ok{background:#CDEBD9;color:#12513A}
.bad{background:#FDE0D8;color:#7A2A12}
.kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:16px}
@media(max-width:600px){.kpis{grid-template-columns:1fr}}
table{width:100%;border-collapse:collapse;font-size:14px}
th{background:var(--deep);color:#fff;text-align:left;padding:8px}
td{padding:8px;border-bottom:1px solid var(--line)}
.barrow{display:flex;align-items:center;gap:10px;margin:8px 0}
.label{width:130px;font-size:14px;flex-shrink:0}
.track{flex:1;background:var(--tint);border-radius:6px;height:24px}
.bar{background:var(--teal);height:24px;border-radius:6px}
.bar.blue{background:#2A6F97}
.val{width:40px;font-weight:700;color:var(--deep);font-size:14px}
</style>
</head>
<body>
<header>
<h1>Hostel Sports Ground &amp; Gym: Water Trip Dashboard</h1>
<p>Based on Unit I Observation 10: students stop playing or exercising to find drinking water.</p>
</header>
<div class="wrap">
<aside class="card" style="align-self:start">
<h2>Trip estimator</h2>
<div class="field">Distance to water point, one way (m)<b>@@D@@</b></div>
<div class="field">Walking speed (m/min)<b>@@S@@</b></div>
<div class="field">Minutes to fill one bottle<b>@@F@@</b></div>
<div class="field">Minutes of session remaining<b>@@L@@</b></div>
<div class="field">Students already waiting<b>@@W@@</b></div>
<div class="formula">R = 2 &times; D &divide; S + (W + 1) &times; F<br>If R &ge; L the student will not return before the session ends.</div>
</aside>
<div class="main">
<section class="card">
<h2>Result</h2>
<div class="row">
<div class="metric"><div class="k">Time away (minutes)</div><div class="v">@@TIMEAWAY@@</div></div>
<div class="status @@STATUSCLASS@@">@@MESSAGE@@</div>
</div>
</section>
<section class="card">
<h2>Trip log</h2>
<div class="kpis">
<div class="metric"><div class="k">Trips recorded</div><div class="v">@@TRIPS@@</div></div>
<div class="metric"><div class="k">Average minutes away</div><div class="v">@@AVERAGE@@</div></div>
<div class="metric"><div class="k">Total student-minutes lost</div><div class="v">@@STUDENTMIN@@</div></div>
</div>
<table>
<thead><tr><th>Date</th><th>Place</th><th>Students left</th><th>Minutes away</th></tr></thead>
<tbody>
@@TABLEROWS@@
</tbody>
</table>
</section>
<section class="card">
<h2>Average minutes away by place</h2>
@@PLACEBARS@@
</section>
<section class="card">
<h2>Minutes away over time</h2>
@@TIMEBARS@@
</section>
</div>
</div>
</body>
</html>
"""

# ---------- Put our values into the page ----------
page = page.replace("@@D@@", str(D))
page = page.replace("@@S@@", str(S))
page = page.replace("@@F@@", str(F))
page = page.replace("@@L@@", str(L))
page = page.replace("@@W@@", str(W))
page = page.replace("@@TIMEAWAY@@", time_away_text)
page = page.replace("@@STATUSCLASS@@", status_class)
page = page.replace("@@MESSAGE@@", message)
page = page.replace("@@TRIPS@@", str(len(trips)))
page = page.replace("@@AVERAGE@@", str(average))
page = page.replace("@@STUDENTMIN@@", str(int(student_minutes)))
page = page.replace("@@TABLEROWS@@", table_rows)
page = page.replace("@@PLACEBARS@@", place_bars)
page = page.replace("@@TIMEBARS@@", time_bars)

# ---------- Save the file and open it ----------
file = open("dashboard_output.html", "w", encoding="utf-8")
file.write(page)
file.close()

print("\nDashboard saved as dashboard_output.html")
webbrowser.open("dashboard_output.html")
