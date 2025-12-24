import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt 

df=pd.read_csv('insurance_data.csv',index_col='index')

########################################## Decide column types ###################

#Numerica : PatientID ,age ,bmi,bloodpressure,claim ,children 
#Categorical : gender,diabetic,smoker 
#Mixed : region

################################### Perform univarite analysis on numerical columns  ##########################

#age
# 1 : null values :  yes 5 values are missing 
# 2 : how distributed : almost normally 
# 3 : outliers :  NO 
df[df['age'].isnull()] # 5 missing values
df['age'].plot(kind='kde') # almost distributed  

#bmi 
# 1 : null values :  No
# 2 : how distributed : perfectly normally distributed  
# 3 : outliers :  Yes
# make a new column and  categorise bmi into healthy,obesity ,etc 

df['bmi'].describe()
df['bmi'].isnull().sum()
df['bmi'].plot(kind='box')
df['bmi'].plot(kind='kde') # or another relevant column


# Making  a new column of bmi type
def bmi_categories(value):
    if pd.isna(value):
        return np.nan
    if value < 18.5:
        return "underweight"
    elif value >= 18.5 and value < 25:
        return "normal"
    elif value >= 25 and value <= 30:
        return "overweight"
    elif value >= 30:
        return "obesity"
    else:
        return value
df['bmi_cat']=df['bmi'].apply(bmi_categories)
    
# bloodpressure 
# 1 : null values :  No
# 2 : how distributed : positively skewed but no problm it should be  
# 3 : outliers :  Yes but possible no need to remove any rows 
# can categorize blood pressure also 

# Making  a new column of bmi type
# can categorize the blood-pressure also.
def blood_pressure_cat(value):
    if pd.isna(value):
        return np.nan

    if value < 120:
        return "normal"
    elif value >= 120 and value < 130:
        return "elevated"
    elif value >= 130 and value < 140:
        return "hbp-stage1" # high blood pressure stage 1
    elif value >= 140 and value < 180:
        return "hbp-stage2" # high blood pressure stage 2
    elif value >= 180:
        return "hypertensive_crisis"
    else:
        return value
df['blood_pressure_cat']=df['bloodpressure'].apply(blood_pressure_cat)


# claim
# Null values : No


####################################### Univariate analysis on categorical columns ##########################

#gender 
# missing values :  no 
# both male and female have almost equal population 


#diabetic
# missing values :  no 
# 52 percent are non diabetic 47 percent are diabetic 

df['diabetic'].isnull().sum()
df['diabetic'].value_counts(normalize=True) * 100

#smoker 
# missing values : no
# distribution 79 percent are non smoker 21 are smoker 

#################################### Bivariate analysis ###############################

###### categorical  : categorical   :  plots avialable crossplot , heatmap , bat plot 

#gender  : diabetic 
pd.crosstab(df['gender'],['diabetic'],normalize='columns')*100 # almost same probability of having diabetics to both male and female 

# gender : smoker 
pd.crosstab(df['gender'],df['smoker'],normalize='columns')*100 # male person are most prone to smoker ..females are less

# diabetic  : smoker 
pd.crosstab(df['diabetic'],df['smoker'],normalize='columns')*100 #  if smoker then more probability of having diabetics 



# age : bmi 
pd.crosstab(df['age'],df['bmi'],normalize='columns')*100