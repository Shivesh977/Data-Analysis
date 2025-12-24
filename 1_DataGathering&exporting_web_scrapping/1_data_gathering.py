import pandas as pd
import numpy as np

# CSV---> Comma Seperated Values

##########################  OPENING CSV FILE From System ###################################

df=pd.read_csv(r"filelocation/filepath") 


##########################  OPENING CSV FILE From URL  ###################################
# Here how to extract data from csv file present at some url .. with the help of url we can extract data from url server
# Loading csv file form server 
import requests
from io import StringIO

url = "https://raw.githubusercontent.com/cs109/2014_data/master/countries.csv" # Url from where we want to access data 
headers = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.14; rv:66.0) Gecko/20100101 Firefox/66.0"}
req = requests.get(url, headers=headers)
data = StringIO(req.text)

print(pd.read_csv(data))


##########################  Sep Parameter ###################################
# Instead of seperating column on basis of comma ... seperate columns on basis of tabs 
# Used for tsv(tab seperated value file ) where tabs are used instead of comma to seperate columns

df=pd.read_csv(r"some tsv filelocation/path",sep='\t') # make columns on basis of tab seperation find tabs to differentiate columns

# If column name is not defined and our first row has become column name we can use name parameter of csv to give column names
df=pd.read_csv(r"....",names=['sno','name','release_year','rating','votes','genres']) # we will pass a list 



############################### Changing Index column #####################
df=pd.read_csv(r"",index_col='col_name')


############### When column name treated as rows #################
df=pd.read_csv(r"",header=1) # first row will become column names 


############## Get only required columns not all columns ############
df=pd.read_csv(r"",usecols=['list_of_column_names'])


#################Skiprows/nrows ############
# we want to skip some rows
df=pd.read_csv(r"",skiprows=[1,2]) # we can write logic as well to skip rows 
# we want only 100 rows 
df=pd.read_csv(r"",nrows=100)


################# Encoding parameters##############
df=pd.read_cvs(r"",encoding='') # to solve problem of encoding parameter 


######################## Skip bad lines ##################################
pd.read_csv('BX-Books.csv', sep=';', encoding="latin-1",error_bad_lines=False) # skip the rows creating problem or error ..may  be because of extra info 8 col are there but in that row 9 info is given


######################## How to change datatype of columns #######
df=pd.read_csv(r"",dtype={'col_name' : int}) # change datatype of col : col_name to integer datatype pass in dictionary 


################### Handling dates #################
# By default dates are stored as strings in csv so we cant utilize functionalities of date format so we have to convert into date format 
df=pd.read_csv(r"",parse_dates=['List_of_columns'])


####################### Converters : applying transformations ##############
def rename(name): # Replace Royal challengers banglore with RCB converting long names into short
    if name =="Royal Challegers Banglore ":
        return "RCB"
    else :
        return name

df=pd.read_csv(r"",converters={'col_name' : rename}) # apply rename function on col_name 
pd.read_csv('IPL Matches 2008-2020.csv',converters={'team1':rename})


##################### na_values parameter #############
# Kis tarah ke values ko NAN values manna hai 
pd.read_csv('aug_train.csv',na_values=['Male']) # replace Male with NAN further we can use dropna or fillna to come up with solution to NAN values 


############################# Loading huge dataset into chunks ##############
dfs = pd.read_csv('aug_train.csv',chunksize=5000) # divide whole dataframes into chunk of dataframes of row size 5000 each 
# for chunks in dfs:
    # print(chunk.shape)
    
    