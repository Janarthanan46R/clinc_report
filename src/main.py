
import csv
import json
from datetime import datetime

# Open the appointment file
file = open("data/KaggleV2-May-2016.csv", "r", encoding="latin-1")

data = csv.DictReader(file)

total = 0
attended = 0
missed = 0

# Store weekday information
weekdays = {
    "Monday": 0,
    "Tuesday": 0,
    "Wednesday": 0,
    "Thursday": 0,
    "Friday": 0,
    "Saturday": 0,
    "Sunday": 0
}

# Store age group information
age_groups = {
    "Children (0-17)": 0,
    "Young Adults (18-35)": 0,
    "Adults (36-59)": 0,
    "Seniors (60+)": 0,
    "Unknown": 0
}

# Read each appointment
for row in data:

    total = total + 1

    if row["No-show"] == "Yes":
        missed = missed + 1

        # Find the appointment weekday
        date = row["AppointmentDay"]
        date = datetime.strptime(date[:10], "%Y-%m-%d")
        day = date.strftime("%A")

        weekdays[day] = weekdays[day] + 1

        # Find the patient age group
        age = int(row["Age"])

        if age < 0:
            age_groups["Unknown"] += 1
        elif age <= 17:
            age_groups["Children (0-17)"] += 1
        elif age <= 35:
            age_groups["Young Adults (18-35)"] += 1
        elif age <= 59:
            age_groups["Adults (36-59)"] += 1
        else:
            age_groups["Seniors (60+)"] += 1

    else:
        attended = attended + 1

# Calculate percentage
percentage = (missed / total) * 100

# Display report
print("\nCLINIC APPOINTMENT REPORT")
print("-------------------------")

print("Total appointments:", total)
print("Patients attended:", attended)
print("Patients missed:", missed)
print("No-show percentage:", round(percentage, 2), "%")

print("\nNO-SHOWS BY WEEKDAY")
print("-------------------")

for day, count in weekdays.items():
    print(day, ":", count)

print("\nNO-SHOWS BY AGE GROUP")
print("---------------------")

for group, count in age_groups.items():
    print(group, ":", count)

file.close()

# Save the report into a CSV file

output_file = open("outputs/clinic_report.csv", "w", newline="", encoding="utf-8")

writer = csv.writer(output_file)

# Write the report heading
writer.writerow(["Clinic Appointment Report"])
writer.writerow(["Total Appointments", total])
writer.writerow(["Patients Attended", attended])
writer.writerow(["Patients Missed", missed])
writer.writerow(["No-show Percentage", round(percentage, 2)])

# Write weekday statistics
writer.writerow([])
writer.writerow(["Weekday", "Missed Appointments"])

for day, count in weekdays.items():
    writer.writerow([day, count])

# Write age group statistics
writer.writerow([])
writer.writerow(["Age Group", "Missed Appointments"])

for group, count in age_groups.items():
    writer.writerow([group, count])

output_file.close()

print("\nReport saved successfully!")


# Create JSON report

report = {
    "total_appointments": total,
    "patients_attended": attended,
    "patients_missed": missed,
    "no_show_percentage": round(percentage, 2),
    "weekday_statistics": weekdays,
    "age_group_statistics": age_groups
}

# Save JSON file
json_file = open("outputs/clinic_report.json", "w")

json.dump(report, json_file, indent=4)

json_file.close()

print("JSON report saved successfully!")
