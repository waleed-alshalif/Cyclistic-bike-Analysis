import numpy as np       
import pandas as pd 
import time
import os

def analyze_data():
    start_time = time.time()
    input_file = r"d:\Cyclistic bike\Datasets\cyclistic_bike_clean.csv"
    output_dir = r"d:\Cyclistic bike\Datasets\summary_tables"
    
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    print(f"Loading cleaned data from {input_file}...")
    df = pd.read_csv(input_file)
    print(f"Loaded {len(df):,} rows.")
    
    print("\n--- Overall Statistics ---")
    mean_ride_length = df['ride_length'].mean()
    max_ride_length = df['ride_length'].max()
    mode_day_of_week = df['day_of_week'].mode()[0]
    
    print(f"Mean ride length: {mean_ride_length:.2f} minutes")
    print(f"Max ride length: {max_ride_length:.2f} minutes")
    print(f"Mode of day of week (1=Sun, 7=Sat): {mode_day_of_week}")
    
    print("\n--- Comparative Analysis (Member vs Casual) ---")
    
    # 1. Average ride_length for members and casual riders
    avg_ride_length_by_user = df.groupby('member_casual')['ride_length'].mean().reset_index()
    print("\nAverage ride length by user type:")
    print(avg_ride_length_by_user)
    avg_ride_length_by_user.to_csv(os.path.join(output_dir, 'avg_ride_length_by_user.csv'), index=False)
    
    # 2. Average ride_length by user type and day_of_week
    avg_length_by_day_and_user = df.groupby(['member_casual', 'day_of_week'])['ride_length'].mean().reset_index()
    print("\nAverage ride length by user type and day of week:")
    # print head to avoid flooding terminal
    print(avg_length_by_day_and_user.head(14)) 
    avg_length_by_day_and_user.to_csv(os.path.join(output_dir, 'avg_length_by_day_and_user.csv'), index=False)
    
    # 3. Number of rides for users by day_of_week
    rides_by_day_and_user = df.groupby(['member_casual', 'day_of_week'])['ride_id'].count().reset_index(name='number_of_rides')
    print("\nNumber of rides by user type and day of week:")
    print(rides_by_day_and_user.head(14))
    rides_by_day_and_user.to_csv(os.path.join(output_dir, 'rides_by_day_and_user.csv'), index=False)
    
    # 4. Total number of rides by user type
    rides_by_user = df.groupby('member_casual')['ride_id'].count().reset_index(name='total_rides')
    print("\nTotal rides by user type:")
    print(rides_by_user)
    rides_by_user.to_csv(os.path.join(output_dir, 'total_rides_by_user.csv'), index=False)

    end_time = time.time()
    print(f"\nAnalysis complete in {end_time - start_time:.2f} seconds.")
    print(f"Summary tables saved to: {output_dir}")

if __name__ == "__main__":
    analyze_data()