import pandas as pd

# first we will fetch database from Amazon AWS  (E : Extract)
# secondly we will apply transformations (T : Transform)
# At last we will upload transformed database to AWS (L : Load )

################## Make database at aws #######################



################## Extract database from AWS server to mysql ##################
# 1 open mysql go for new connection
# give username , give host ...we will get host/domain form aws server ..copy paste 
# give port no ... port no is also given by aws ....copy/paste
# give password 
# make connection .... now we have succesfully made connection with aws and have extracted data from AWS to our server 

######################### Make sql connection with python #######################
import mysql.connector
conn=mysql.connector.connect(host='awsserverdomain',user='username',password='123',database='database_name') # it return us a connection object on which we can perform various functions


############################## Extracting tables ############################
delievery=pd.read_sql_query('select * from delievery',conn)
player=pd.read_sql_query('select * from player',conn)
player_captain=pd.read_sql_query('select * from player_captain',conn)

# Succesfully extracted tables from ipl database 

############################ Transformation stage ##########################
# we want to tranform in following form
 
# player_id   player    Dream11_Score 