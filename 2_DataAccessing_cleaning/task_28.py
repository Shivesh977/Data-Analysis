import pandas as pd

# you can read the dataset by upload the excel file; here I am using same file's link
df = pd.read_excel("https://api.onedrive.com/v1.0/shares/u!aHR0cHM6Ly8xZHJ2Lm1zL3UvcyFBaXFkWEN4UFR5ZGhvb2c4Y2tMTi02Q3c1NWZ6SWc_ZT1FV2daNWQ/root/content")
df.head()
print(df)