# Cyclistic Bike-Share Case Study 🚲

Welcome to my Capstone Project for the **Google Data Analytics Professional Certificate**. This project analyzes historical bike-trip data from a fictional company, *Cyclistic*, to understand how different types of riders use the service and to recommend data-driven marketing strategies.

## 🎯 The Business Task

The primary goal of this analysis is to identify key differences between **casual riders** and **annual members** to help the marketing team design a strategy to convert casual riders into annual members.

**Key Questions Answered:**
1. How do annual members and casual riders use Cyclistic bikes differently?
2. Why would casual riders buy Cyclistic annual memberships?
3. How can Cyclistic use digital media to influence casual riders to become members?

## 📂 Project Structure

This repository is organized to follow the six phases of the Data Analysis process (Ask, Prepare, Process, Analyze, Share, Act):

- **`/Notebooks`**: Contains detailed Markdown documents for each phase of the analysis.
  - `ask.md`: Business task and stakeholder details.
  - `prepare.md`: Data sources and organization.
  - `process.md`: Data cleaning and manipulation steps.
  - `analyze.md`: Summary of analysis and calculations.
  - `act.md`: Final recommendations and next steps.
- **`/Scripts`**: Python scripts used to process, clean, and analyze the large datasets.
  - `concat_datasets.py`: Combines monthly data into a single dataset.
  - `process_data.py`: Cleans data and creates new calculated columns.
  - `analyze_data.py`: Generates aggregations and insights.
- **`/Dashboard`**: Contains a web-based interactive dashboard built with HTML, CSS, and JavaScript to visualize the key findings.
- **`/Documentation`**: Contains the original Case Study PDF guidelines.
- **`dashbord.png`**: A preview snapshot of the visualization dashboard.

*(Note: The raw trip data files located in the `Datasets` folder are ignored from this repository due to GitHub's file size limits.)*

## 🛠️ Tools Used

- **Python (Pandas, Numpy):** Data aggregation, cleaning, and analysis of over 5 million rows of data.
- **HTML / CSS / JavaScript:** Custom-built interactive dashboard for sharing insights.
- **Markdown:** Detailed project documentation.

## 📊 Key Findings

1. **Trip Duration:** Casual riders take trips that are, on average, **twice as long** (28 minutes) compared to annual members (12 minutes).
2. **Weekly Patterns:** Casual rider usage peaks on **weekends**, whereas member usage peaks on **weekdays** (indicating commuting behavior).
3. **Usage Intent:** Members use the service primarily for routine commuting, while casual riders use it for leisure and tourism.

## 💡 Recommendations

1. **"Weekend Warrior" Membership:** Introduce a new membership tier specifically for weekend use, or offer a discounted annual membership highlighting weekend benefits.
2. **Cost-Benefit Campaign:** Develop a marketing campaign that illustrates the cost savings of an annual membership for long trips (exceeding 20 minutes).
3. **Seasonal Promotions:** Launch a "Summer Member" early-bird discount in May to capture casual riders at the start of their peak usage season.

---
*Created by Waleed. Feel free to explore the code and documentation!*
