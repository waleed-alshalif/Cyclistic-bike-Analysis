import pandas as pd
import numpy as np
import time

def process_data():
    start_time = time.time()
    input_file = r"d:\Cyclistic bike\Datasets\cyclistic_bike.csv"
    output_file = r"d:\Cyclistic bike\Datasets\cyclistic_bike_clean.csv"
    
    print(f"Loading data from {input_file}...")
    # Read the data
    df = pd.read_csv(input_file)
    
    initial_rows = len(df)
    print(f"Initial row count: {initial_rows:,}")
    
    print("Checking for duplicate ride IDs...")
    df.drop_duplicates(subset=['ride_id'], inplace=True)
    print(f"Rows after removing duplicates: {len(df):,}")
    
    print("Converting timestamps...")
    df['started_at'] = pd.to_datetime(df['started_at'], format='mixed')
    df['ended_at'] = pd.to_datetime(df['ended_at'], format='mixed')
    
    print("Calculating ride length and day of week...")
    # Calculate ride length in minutes
    df['ride_length'] = (df['ended_at'] - df['started_at']).dt.total_seconds() / 60.0
    
    # Calculate day of week (1 = Sunday, 7 = Saturday) to match the prompt requirements
    # pandas dayofweek: Monday=0, Sunday=6
    # So we want (dayofweek + 1) % 7 + 1? No, 
    # Mon=0 -> 2, Tue=1 -> 3, Wed=2 -> 4, Thu=3 -> 5, Fri=4 -> 6, Sat=5 -> 7, Sun=6 -> 1
    # formula: (df['started_at'].dt.dayofweek + 1) % 7 + 1

    df['day_of_week'] = (df['started_at'].dt.dayofweek + 1) % 7 + 1
    
    print("Filtering invalid ride lengths...")
    # Remove rides that are 0 minutes or negative
    df = df[df['ride_length'] > 0]
    
    # Optionally remove test rides (identified by 'test' in station name, but keep it simple for now)
    
    final_rows = len(df)
    print(f"Final row count after filtering: {final_rows:,}")
    print(f"Total rows removed: {initial_rows - final_rows:,} ({(initial_rows - final_rows)/initial_rows * 100:.2f}%)")
    
    print(f"Saving cleaned data to {output_file}...")
    df.to_csv(output_file, index=False)
    
    end_time = time.time()
    print(f"Data processing complete in {end_time - start_time:.2f} seconds.")

if __name__ == "__main__":
    process_data()
