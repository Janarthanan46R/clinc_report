# Clinic No-Show Reporter

## About the Project

This is my beginner Python project. It helps clinic managers understand patient appointment statistics.

The program reads appointment data from a CSV file and calculates how many patients attended and how many missed their appointments.

## Features

- Reads patient appointment data from a CSV file.
- Counts total appointments.
- Counts attended appointments.
- Counts missed appointments.
- Calculates the no-show percentage.
- Shows missed appointments by weekday.
- Shows missed appointments by patient age group.
- Saves reports in CSV and JSON formats.

## Technologies Used

- Python
- CSV module
- JSON module
- Git and GitHub
- Visual Studio Code

## Project Structure

```text
clinical_report/
│
├── data/
│   └── appointments.csv
│
├── src/
│   └── main.py
│
├── outputs/
│   ├── clinic_report.csv
│   └── clinic_report.json
│
├── README.md
└── .gitignore
```

## How to Run

1. Install Python.
2. Download the appointment dataset.
3. Place the CSV file inside the data folder.
4. Open the project in VS Code.
5. Run this command:

```bash
python src/main.py
```

## Dataset

Kaggle Medical Appointment No-Shows Dataset:

https://www.kaggle.com/datasets/joniarroba/noshowappointments

## Author

Created as a beginner Python project to learn data analysis and programming.