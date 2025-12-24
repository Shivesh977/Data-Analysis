import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt


# Steps of data analysis
# 1 : Data gathering  
# 2 : Data assesing
# 3 : Data Cleaning 
# 4 : Performing EDA
# 5 : Feature Engeenering 
# 6 : Conclusion 

######################################################  Data gathering ########################################################################
df=pd.read_csv('mobiles1.csv').drop(columns=['memory','warranty','camera'])
###################################################### Data Assesing ######################################################################
##### Summary of dataset 
# We have a csv file named mobiles1.csv in which data of multiples phones are stored ..data related to its camera,ram,processor,display etc 

##### Summary of each column what info does it convey 
# battery : Battery capacity of smartphone
# display : Display size of smartphone
# name : Name of smartphone
# price : Price of smartphone
# processor : Processore type of smartphone 
# Rating : rating of smartphone
# reviews : review of that smartphone 

##### Manual and auto assesment : Issues with data set

## Battery:
# No null values 
# we have to extract numbers from column  and convert into integer or float data type ----- : Tidiness issue 
df['battery'].isnull().sum()
df['battery'].describe()

##display : 
# No null values 
# Extract size and remove rest data ------ : Tideness Issue 

df['display'].isnull().sum() 
df['display'].value_counts()

## name:
# no null values 
# Extract name ,color and storage from name ... make three new columns ------ : Tideness issue

df['name'].isnull().sum()
df['name'].value_counts()

## price:
# no null values 

## Processor
# 1 null value fill it manually ------ : completeness 
# some contains warranty data replace that with nan ------- : validity 
df[df['processor'].str.contains('Warranty', na=False)]

## rating:
# Null values are present replace them using knn immuter ------ : completeness

## reviews:
# Null values are present reaplace them using knn imputer  -------  : completeness
# extract numerical values from reviews and convert data type to integer ------ : Tideness 

## storage:
# remove gb from storeage and convert data type into int  : Tideness

################################################################### Data cleaning ############################################################

####### Filling all null values using knn imputer 
from sklearn.impute import KNNImputer
import pandas as pd

# Select only numeric columns 
numeric_df = df.select_dtypes(include=['float64', 'int64'])

# Initialize KNN Imputer
imputer = KNNImputer(n_neighbors=2)

# Impute missing values
imputed_array = imputer.fit_transform(numeric_df)

# Convert back to DataFrame
imputed_numeric_df = pd.DataFrame(imputed_array, columns=numeric_df.columns)

# Combine with non-numeric columns (if needed)
non_numeric_df = df.drop(columns=numeric_df.columns)
df_final = pd.concat([imputed_numeric_df, non_numeric_df.reset_index(drop=True)], axis=1)

df=df_final # ALL null values are filled using knn imputer 

###### solving issues of each column 

### Battery: extract number from columns and convert into integer data type 
df['battery']=df['battery'].str.split(' ', expand=True)[0]
df['battery'] = df['battery'].astype(int)

### display : 
df['display']=df['display'].str.split(' ',expand=True)[0] # extracting numerical values
df['display']=df['display'].astype(float) # converting to float 

### Name :
df['color']=df['name'].str.split('(',expand=True)[1].str.split(')',expand=True)[0].str.split(',')[0][0] # extracting color of phones
df['storage']=df['name'].str.split('(',expand=True)[1].str.split(')',expand=True)[0].str.split(',')[0][1] # extracting storage 
df['name']=df['name'].str.split('(',expand=True)[0] # extracting name 

### Reviews:
df['reviews']=df['reviews'].str.split(' ',expand=True)[0]  # extracting numerical values from reviews
df['reviews']=df['reviews'].str.replace(',','')
df['reviews']=df['reviews'].astype(float) # converting datatype to float

### Processor : 
df.loc[825,'processor']='Qualcomm Snapdragon 675 AIE octa-core processor' # filling missing value manually
df['processor'] = df['processor'].apply(lambda x: np.nan if 'Warranty' in str(x) else x) # filling wrong value with nan
df['processor'] = df['processor'].apply(lambda x: np.nan if 'warranty' in str(x) else x)
df['processor'] = df['processor'].fillna('Quallcom Snapdragon')  # all nan values is replaced with qualcomm snapdragon
df['processor']=df['processor'].str.split('Processor',expand=True)[0] #extracting only processor name

df.to_excel('cleaned_mobile.xlsx')

##############################################################################################################################