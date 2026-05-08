import pandas as pd
import glob

folder_path = "D:/Cyclistic bike/Datasets/" 

all_files = glob.glob(folder_path+ "*.csv")
print(f"the first is running ")

df_list = []

for i, file in enumerate(all_files):
    df = pd.read_csv(file)
    df_list.append(df)
    print(f"the second is running")

combinate = pd.concat(df_list, ignore_index=True)
print(f"the third is running")

combinate.to_csv(folder_path + "last.csv", index=False)
print(f"finish good ")

