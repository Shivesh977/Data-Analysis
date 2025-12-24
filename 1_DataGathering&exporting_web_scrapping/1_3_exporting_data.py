################# How to Export csv,excel,html,sql files etc ###############
import pandas as pd

########### Exporting to csv file ##################

df=pd.read_csv('deliveries.csv')  # importing csv file 


# now we want total balls played by each ipl team 
temp_df=df.groupby('batting_team')['ball'].sum()
temp_df.to_csv('Batting_team_total_balls.csv') # new csv file is exported in folder with name Batting_team_total_balls

### exporting in excel format 
temp_df.to_excel('Batsman.xlsx')

### exporting in html  format
temp_df = temp_df.to_frame()  # convert Series to DataFrame
temp_df.to_html('batsman.html')

### exporting in json format 
temp_df.to_json('vatsman.json')