# Study Time Tracker

## Program plan
- Each record contains `day` (1-7), `subject`, and `minutes` (positive whole number).
- `StudySession` stores one record.
- A menu loop calls functions to add, view, analyze, plot, or exit.
- Records are stored in `study_log.csv`, so they remain available after restarting.

## Requirements
Python 3.9+ and these libraries:
```bash
python -m pip install numpy pandas matplotlib
```

## Run
Keep `study_tracker.py` and `study_log.csv` in the same folder, then run:
```bash
python study_tracker.py
```
Choose:
1. Add a session
2. View saved sessions
3. Show study summary
4. Display charts
5. Exit

The charts are also saved as `subject_study_chart.png` and `daily_study_chart.png`.

## Sample CSV records
The supplied CSV contains 12 sessions across Python, Mathematics and Physics, on seven different days (there are at least five distinct days).

## Sample analysis
- Total study time: **605 minutes**
- Average per session: **50.42 minutes**
- Longest session: **70 minutes**

### Total minutes by subject
subject
Mathematics    225
Python         220
Physics        160

### Total minutes by day
day
Monday       105
Tuesday       90
Wednesday     90
Thursday      70
Friday       105
Saturday      50
Sunday        95

## Test results
| Test | Input / action | Expected result |
|---|---|---|
| Valid entry | Day `2`, subject `Python`, minutes `45` | Record is appended and success message appears |
| Invalid minutes | Day `1`, subject `Python`, minutes `abc` (or `0`) | Clear validation message; invalid record is not saved |
| Missing CSV | Temporarily rename or move `study_log.csv`, then run the program | Program creates a new CSV with the required header and reports that the file was missing; viewing/analysis then reports no records |

## Two observations from the sample charts
1. **Mathematics** has the highest total study time among the three subjects.
2. **Monday and Friday** are tied for the highest recorded daily study time (105 minutes each); **Saturday** has the lowest total (50 minutes).

## Submission checklist
- `study_tracker.py` — complete runnable source code
- `study_log.csv` — sample records
- `subject_study_chart.png` — subject bar chart
- `daily_study_chart.png` — day-wise line chart
- `README.md` — setup, run instructions, tests and observations
