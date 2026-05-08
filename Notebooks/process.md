# Phase 3: Process

## 1. Guiding Questions

**What tools are you choosing and why?**
I chose Python (specifically the `pandas` library) because the dataset [cyclistic_bike.csv](file:///d:/Cyclistic%20bike/Datasets/cyclistic_bike.csv) is extremely large (over 1.25 GB, with nearly 7 million rows). Spreadsheet programs like Excel or Google Sheets would likely crash or run extremely slowly with this much data. Python is built for robust data manipulation of large datasets.

**Have you ensured your data’s integrity?**
Yes, during the processing phase, the data was checked against expectations. Duplicates and invalid records were handled to maintain the integrity of valid ride data.

**What steps have you taken to ensure that your data is clean?**
I wrote a Python script (`d:\Cyclistic bike\Code\process_data.py`) to automate and standardize the cleaning process. The script performs the following actions:
1.  Loads the dataset into a pandas DataFrame.
2.  Removes any duplicate rows based on the unique `ride_id` column.
3.  Converts the `started_at` and `ended_at` strings into standard `datetime` objects, handling mixed timestamp formats present in the raw data.
4.  Calculates a new `ride_length` column in minutes.
5.  Calculates a new `day_of_week` column where 1 = Sunday and 7 = Saturday.
6.  Filters out any rides where `ride_length` is less than or equal to 0 minutes, eliminating invalid data points likely caused by docked adjustments or mechanical checks.

**How can you verify that your data is clean and ready to analyze?**
The script outputs row counts before and after the filtering processes to confirm how many rows were affected. Once completed, a sample of the new file `cyclistic_bike_clean.csv` can be inspected to ensure the new columns are present and correctly formatted.

**Have you documented your cleaning process so you can review and share those results?**
Yes, the script itself ([process_data.py](file:///d:/Cyclistic%20bike/Code/process_data.py)) serves as reproducible documentation, and this markdown file summarizes the steps taken.

## 2. Key Tasks Completed
*   Checked data for errors and handled duplicates/invalid durations.
*   Chose tools (Python/Pandas).
*   Transformed the data by formatting datetimes and adding `ride_length` and `day_of_week`.
*   Documented the process here.

## 3. Deliverable

**Documentation of any cleaning or manipulation of data:**
All data cleaning was performed via a Python script. Starting with approximately 6.9 million rows, the script:
1. Removed exact duplicates on `ride_id`.
2. Created standard variables: `ride_length` (in minutes) and `day_of_week` (integer 1-7).
3. Filtered out rides with a length of 0 minutes or less.
The final, clean dataset was saved locally as `cyclistic_bike_clean.csv` in the `Datasets` folder, ready for aggregation and analysis in the next phase.
