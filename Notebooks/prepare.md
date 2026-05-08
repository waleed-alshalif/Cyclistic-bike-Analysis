# Phase 2: Prepare

## 1. Guiding Questions

**Where is your data located?**
The data is located locally on the machine in the directory `d:\Cyclistic bike\Datasets`.

**How is the data organized?**
The dataset is organized as a single CSV file named [cyclistic_bike.csv](file:///d:/Cyclistic%20bike/Datasets/cyclistic_bike.csv). This file consolidates the historical trip data.

**Are there issues with bias or credibility in this data? Does your data ROCCC?**
*   **Reliable:** The data is assumed to be accurate and complete as it is collected directly from the bike-share system's tracking mechanisms.
*   **Original:** The data is first-party data collected by Cyclistic (in this case study, Motivate International Inc.).
*   **Comprehensive:** It contains all the necessary data points (start/end times, stations, user types) to answer the business question. 
*   **Current:** The dataset contains recent historical data (up to the date it was extracted).
*   **Cited:** The data is provided under license by Motivate International Inc.

**How are you addressing licensing, privacy, security, and accessibility?**
The data is public and provided under a specific license that allows for its use. Privacy is maintained as the dataset has been stripped of personally identifiable information (PII). We cannot connect pass purchases to credit card numbers or determine riders' personal addresses.

**How did you verify the data’s integrity?**
Initial integrity checks (which will be fully executed in the Process phase) involve ensuring all columns contain the expected data types and that there are no missing critical values (like user type).

**How does it help you answer your question?**
By analyzing the trip start and end times, locations, and the `member_casual` classification, we can identify patterns such as average ride length, preferred days of the week, and popular routes for both casual riders and annual members.

**Are there any problems with the data?**
Potential problems, to be further investigated in the processing phase, may include missing station names or IDs, rides with negative duration (due to maintenance or errors), or test rides that should be excluded from the analysis.

## 2. Key Tasks Completed
*   Downloaded data and stored it appropriately in `d:\Cyclistic bike\Datasets`.
*   Identified the specific file to use: [cyclistic_bike.csv](file:///d:/Cyclistic%20bike/Datasets/cyclistic_bike.csv).
*   Confirmed the credibility and constraints (privacy) of the data source.

## 3. Deliverable

**A description of all data sources used:**
The primary data source is the [cyclistic_bike.csv](file:///d:/Cyclistic%20bike/Datasets/cyclistic_bike.csv) file, located in the `Datasets` directory. This is public data made available by Motivate International Inc. under license. It contains historical bike trip data for Cyclistic, including ride IDs, rideable types, start and end times, start and end stations (names and IDs), geographical coordinates, and rider type (casual or member). Personally identifiable information has been removed to ensure privacy.
