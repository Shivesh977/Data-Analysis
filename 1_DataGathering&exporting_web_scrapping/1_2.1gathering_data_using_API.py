################ Here we will learn to gather data / retreive data from api of website ////
import pandas as pd
import numpy as np
import requests

response=requests.get('api_url from website') # we will give url from where we have to extract data 
pd.DataFrame(response.json()) # converting retreived json file into dataframe

# now we have 428 pages and at single time we can retreive only single page our table is distributed into 428 pages so we will use loop 
# we will append new dataframe to older one at last we will get final big dataframe consisting all values 

df=pd.DataFrame() # empty dataframe 

for i in range(1,429):
    response=requests.get('api_url from website{}'.format(i))  # i ka valeu is equal to page no ka value 
    temp_df=pd.DataFrame(response.json())
    df=df.append(temp_df,ignore_index=True)
    
# now df consist of all values from all pages 

# exporting in csv file 
df.to_csv('moves.csv')