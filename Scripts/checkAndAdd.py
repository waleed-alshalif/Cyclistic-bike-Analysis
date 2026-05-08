import pandas as pd

folder_path = 'D:/Cyclistic bike/Datasets/cyclistic_bike.csv'

Cyclistic_Data = pd.read_csv(folder_path)

# print(f"the head is :" , Cyclistic_Data.head())
# print("-----------------------------")
# print(f"the tail is :" , Cyclistic_Data.tail())
# print("-----------------------------")
# print(f"the info is :" , Cyclistic_Data.info())
# print("-----------------------------")
# print(f"the shape is :" , Cyclistic_Data.shape)
# print("-----------------------------")
# print(f"the columns is :" , Cyclistic_Data.columns)
# print("-----------------------------")
# print(f"the dtypes is :" , Cyclistic_Data.dtypes)
# print("-----------------------------")
# print(f"the describe is :" , Cyclistic_Data.describe())
# print("-----------------------------")
# print(f"the isnull is :" , Cyclistic_Data.isnull().sum())
# print("-----------------------------")
# print(f"the duplicated is :" , Cyclistic_Data.duplicated().sum())
# print("-----------------------------")
# print(f"the unique is :" , Cyclistic_Data.nunique())
# print("-----------------------------")
# print(f"the value_counts is :" , Cyclistic_Data.value_counts())
# print("-----------------------------")
# print(f"the mode is :" , Cyclistic_Data.mode())
# print("-----------------------------")
# print(f"the median is :" , Cyclistic_Data.median())
# print("-----------------------------")
# print(f"the std is :" , Cyclistic_Data.std())
# print("-----------------------------")
# print(f"the min is :" , Cyclistic_Data.min())
# print("-----------------------------")
# print(f"the max is :" , Cyclistic_Data.max())
# print("-----------------------------")
# print(f"the sum is :" , Cyclistic_Data.sum())
# print("-----------------------------")
# print(f"the mean is :" , Cyclistic_Data.mean())
# print("-----------------------------")
# print(f"the count is :" , Cyclistic_Data.count())


print("####################################")

# use to convert the data type to the datetime 
Cyclistic_Data['started_at'] = pd.to_datetime(Cyclistic_Data['started_at'], format='mixed')
Cyclistic_Data['ended_at'] = pd.to_datetime(Cyclistic_Data['ended_at'], format='mixed')
print(Cyclistic_Data.info())

print("####################################")

# use to the calculate the length ride by substring the end - start 
Cyclistic_Data['ride_length'] = Cyclistic_Data['ended_at'] - Cyclistic_Data['started_at']
print(Cyclistic_Data.info())

print("####################################")

# calculate the length ride to minutes 
Cyclistic_Data['ride_length_minutes'] = Cyclistic_Data['ride_length'].dt.total_seconds() / 60

# show all the columns l am created 
print(Cyclistic_Data[['started_at', 'ended_at', 'ride_length', 'ride_length_minutes']].head())

# show the mean from the column (ride_length_minutes) by minutus 
print(f" mean the ride : {Cyclistic_Data['ride_length_minutes'].mean():.2f} munitus")

print("####################################")

# Cyclistic_Data['day_of_week_num'] = Cyclistic_Data['started_at'].dt.dayofweek
# days = {0: 'Monday', 1: 'Tuesday', 2: 'Wednesday', 3: 'Thursday', 4: 'Friday', 5: 'Saturday', 6: 'Sunday'}
# Cyclistic_Data['day_of_week'] = Cyclistic_Data['day_of_week_num'].map(days)

# print(Cyclistic_Data[['started_at', 'day_of_week_num', 'day_of_week']].head())
# print(Cyclistic_Data['day_of_week'].value_counts())

# print("####################################")

# Cyclistic_Data['month'] = Cyclistic_Data['started_at'].dt.month
# Cyclistic_Data['hour'] = Cyclistic_Data['started_at'].dt.hour

# print(Cyclistic_Data[['started_at', 'month', 'hour']].head())