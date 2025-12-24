import pandas as pd
import numpy as np

########################### Gathering data from Excel file  .xlxs file ########
df = pd.read_excel(r'C:\Users\DELL\OneDrive\Desktop\Datafile_csv\mapofindia.xlsx') # importing excel file 

# If we want sheet 2 under same excel file
df = pd.read_excel(r'C:\Users\DELL\OneDrive\Desktop\Datafile_csv\mapofindia.xlsx',sheet_name='sheet_name')

# Same functions and parameters as of csv file all other things are same 


##################################### Importing textual data .txt ########## 
df=pd.read_csv(r"filepath.txt",sep='/t') # tab seperated text file


############################### importing json file ####################
# Woking with JSON
pd.read_json('train.json') # json file name/path 
# Acessing json file from url
pd.read_json('https://api.exchangerate-api.com/v4/latest/INR')


########################### Importing SQL file ################
# pip install mysql connector
import mysql.connector

conn = mysql.connector.connect(host='localhost',user='root',password='',database='database_name') # building connection
df = pd.read_sql_query("SELECT * FROM countrylanguage",conn)