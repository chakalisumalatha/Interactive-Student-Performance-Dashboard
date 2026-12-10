# Interactive Student Performance Dashboard (Task 3)

## Objective
Create an interactive dashboard to explore student marks and attendance, compare subject averages, filter student records, and download an individual student report.

## Technologies
- Python
- Pandas
- Streamlit
- Matplotlib

## Files
- `app.py` — Streamlit dashboard
- `student_data.csv` — illustrative sample dataset
- `requirements.txt` — dependencies

## Run the dashboard
1. Install Python.
2. Open a terminal in this project folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the app:
   ```bash
   streamlit run app.py
   ```
5. Open the local address shown in the terminal (usually `http://localhost:8501`).

## Features
- Filter students by name and minimum attendance.
- View class average and average attendance.
- Compare student averages and subject averages.
- View attendance versus average marks.
- Download a selected student's report as a text file.

## Note
The included CSV is demonstration data created for this sample project. Replace it with your own permitted project dataset before presenting results as your actual findings. This is a proposed extension, not a confirmed official InfozaTech task.
