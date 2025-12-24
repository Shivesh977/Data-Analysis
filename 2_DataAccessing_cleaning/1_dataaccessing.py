import pandas as pd
import numpy as np 
import re

#importing all files 
patients=pd.read_csv(r"D:\Data Science\DataAnalysis\2_DataAccessing_cleaning\patients.csv")
treatments = pd.read_csv('treatments.csv')
adverse_reactions = pd.read_csv('adverse_reactions.csv')
treatments_cut = pd.read_csv('treatments_cut.csv')

############################# First step is to write summary of dataset provided  #################################

# 1. Write a summary for your data
# This is a dataset about 500 patients of which 350 patients participated in a clinical trial. None of the patients were using Novodra (a popular injectable insulin) or Auralin (the oral insulin being researched) as their primary source of insulin before. All were experiencing elevated HbA1c levels.

# All 350 patients were treated with Novodra to establish a baseline HbA1c level and insulin dose. After 4 weeks, which isn’t enough time to capture all the change in HbA1c that can be attributed by the switch to Auralin or Novodra:

# 175 patients switched to Auralin for 24 weeks
# 175 patients continued using Novodra for 24 weeks
# Data about patients feeling some adverse effects is also recorded.


############################## Second step is to give description of every columns of every table ##################

# 2. Write Column descriptions

# Table -> patients:
# patient_id: the unique identifier for each patient in the Master Patient Index (i.e. patient database) of the pharmaceutical company that is producing Auralin
# assigned_sex: the assigned sex of each patient at birth (male or female)
# given_name: the given name (i.e. first name) of each patient
# surname: the surname (i.e. last name) of each patient
# address: the main address for each patient
# city: the corresponding city for the main address of each patient
# state: the corresponding state for the main address of each patient
# zip_code: the corresponding zip code for the main address of each patient
# country: the corresponding country for the main address of each patient (all United states for this clinical trial)
# contact: phone number and email information for each patient
# birthdate: the date of birth of each patient (month/day/year). The inclusion criteria for this clinical trial is age >= 18 (there is no maximum age because diabetes is a growing problem among the elderly population)
# weight: the weight of each patient in pounds (lbs)
# height: the height of each patient in inches (in)
# bmi: the Body Mass Index (BMI) of each patient. BMI is a simple calculation using a person's height and weight. The formula is BMI = kg/m2 where kg is a person's weight in kilograms and m2 is their height in metres squared. A BMI of 25.0 or more is overweight, while the healthy range is 18.5 to 24.9. The inclusion criteria for this clinical trial is 16 >= BMI >= 38.

# Table -> treatments and treatment_cut:
# given_name: the given name of each patient in the Master Patient Index that took part in the clinical trial
# surname: the surname of each patient in the Master Patient Index that took part in the clinical trial
# auralin: the baseline median daily dose of insulin from the week prior to switching to Auralin (the number before the dash) and the ending median daily dose of insulin at the end of the 24 weeks of treatment measured over the 24th week of treatment (the number after the dash). Both are measured in units (shortform 'u'), which is the international unit of measurement and the standard measurement for insulin.
# novodra: same as above, except for patients that continued treatment with Novodra
# hba1c_start: the patient's HbA1c level at the beginning of the first week of treatment. HbA1c stands for Hemoglobin A1c. The HbA1c test measures what the average blood sugar has been over the past three months. It is thus a powerful way to get an overall sense of how well diabetes has been controlled. Everyone with diabetes should have this test 2 to 4 times per year. Measured in %.
# hba1c_end: the patient's HbA1c level at the end of the last week of treatment
# hba1c_change: the change in the patient's HbA1c level from the start of treatment to the end, i.e., hba1c_start - hba1c_end. For Auralin to be deemed effective, it must be "noninferior" to Novodra, the current standard for insulin. This "noninferiority" is statistically defined as the upper bound of the 95% confidence interval being less than 0.4% for the difference between the mean HbA1c changes for Novodra and Auralin (i.e. Novodra minus Auralin).

# Table -> adverse_reactions
# given_name: the given name of each patient in the Master Patient Index that took part in the clinical trial and had an adverse reaction (includes both patients treated Auralin and Novodra)
# surname: the surname of each patient in the Master Patient Index that took part in the clinical trial and had an adverse reaction (includes both patients treated Auralin and Novodra)
# adverse_reaction: the adverse reaction reported by the patient

# ############################### Step 3 is to write additonal information  if given or available ##################################

# 3. Add any additional information
# Additional useful information:

# Insulin resistance varies person to person, which is why both starting median daily dose and ending median daily dose are required, i.e., to calculate change in dose.
# It is important to test drugs and medical products in the people they are meant to help. People of different age, race, sex, and ethnic group must be included in clinical trials. This diversity is reflected in the patients table.

########################################################  TYEPS OF ASSEMENT ###################################################

# There are 2 types of assessment styles

# Manual - Looking through the data manually in google sheets
# Programmatic - By using pandas functions such as info(), describe() or sample()

####################################################### ASSEMENT BEGINS ###################################################

# export data for manual assessment

with pd.ExcelWriter('clinical_trials.xlsx') as writer:
  patients.to_excel(writer,sheet_name='patients')
  treatments.to_excel(writer,sheet_name='treatments')
  treatments_cut.to_excel(writer,sheet_name='treatments_cut')
  adverse_reactions.to_excel(writer,sheet_name='adverse_reactions') # exporting data in excel in four different sheets for manual assement 
  
  
############################################ Issues with the dataset ###########################################################
# Dirty Data

# Table - Patients

# patient_id = 9 has misspelled name 'Dsvid' instead of David  : accuracy
# state col sometimes contain full name and some times abbrivietation :  consistency
# zip code col has entries with 4 digit : validity
# data missing for 12 patients in address,city, state,zip_code ,country, contact : completion
# incorrect data type assigned to sex, zip code, birthdate : validity
# duplicate entries by the name of John Doe : accuracy
# one patient has weight = 48 pounds : accuracy
# one patient has height = 27 inches : accuracy

# Table - Treatments & Treatments_cut
# given_name and surname col is is all lower case :  consistency
# remove u from Auralin and Novadra cols  : validity
# '-' in novadra and Auralin col treated as nan : validity
# missing values in hba1c_change col : completion
# 1 duplicate entry by the name Joseph day : accuracy
# in hba1c_change 9 instead of 4 : accuracy

# Table - Adverse_reactions
# given_name and surname are all in lower case : consistency

# Messy Data

# Table - Patients
# contact col contains both phone and email

# Table - Treatments & Treatments_cut
# Auralin and Novadra col should be split into 2 cols start and end dose
# merge both the tables

# Table - Adverse_reactions
# This table should not exist independently

###################################################### AUTO ASSEMENT ##############################################################

# head and tail

# sample # gives randomly selected rows 

# info # patients.info() # gives no of rows in which col null values are present , data type of each col ..
# After performing this we come to know that 12 patienst have missing data , incorrect data type to birthdate,sex,zipcode 
patients[patients['address'].isnull()] # gives the rows having null values 
# isnull
# duplicated
# describe

####################################################### Data Quality Dimensions ########################################

# Data Quality Dimensions : Only for Dirty Data not for missing data 

# Completeness -> is data missing?
# Validity -> is data invalid -> negative height -> duplicate patient id
# Accuracy -> data is valid but not accurate -> weight -> 1kg
# Consistency -> both valid and accurate but written differently -> New Youk and NY

# Order of severity
# Completeness >- Validity >- Accuracy >- Consistency   # completeness issues is most dangerous 

############################################################ DATA CLEANING ORDER ######################################

# Quality -> Completeness
# Tidiness
# Quality -> Validity
# Quality -> Accuracy
# Quality -> Consistency

################################################ Steps involved in Data cleaning #################

# Define
# Code
# Test

# Always make sure to create a copy of your pandas dataframe before you start the cleaning process

###################################### MAKING A COPY OF ALL FILES #####################################
patients_df = patients.copy()
treatments_df = treatments.copy()
treatments_cut_df = treatments_cut.copy()
adverse_reactions_df = adverse_reactions.copy()

############################################  STARTING CLEANING ########################################

               ######  First we will solve the completeness related problems  #######

# Define
#1 replace all missing values of patients df with no data
# sub hba1c_start from hba1c_end to get all the change values
# in patients table we will use regex to separate email and phone

patients_df.fillna('no data',inplace=True)  # 12 patiensts has missing data as of now we can't do anything so write no data instead

treatments_df['hba1c_change']= treatments_df['hba1c_start'] - treatments_df['hba1c_end']  # hb1ac change is difference of hb1ac start and end so perform that operation
treatments_cut_df['hba1c_change']= treatments_cut_df['hba1c_start'] - treatments_cut_df['hba1c_end'] 

          ########## Tideness Related Issues ############
#seperate phone number and email from contact column of patients using regex
 
def find_contact_details(text: str) -> tuple: # function to seperate phone number and email 
    # if the value is NaN, then return it
    if pd.isna(text):
        return np.nan
    
    # create the phone number pattern
    phone_number_pattern = re.compile(r"(\+[\d]{1,3}\s)?(\(?[\d]{3}\)?\s?-?[\d]{3}\s?-?[\d]{4})")
    # find the phone number from the value/text, as a result we will get a list
    phone_number  = re.findall(phone_number_pattern, text)

    # if length is 0, then the regex can't find any ph number, then define with NaN
    if len(phone_number) <= 0:
        phone_number = np.nan
    # if the country code is attached with the ph number, for that case, the first
    # element will be the country code and the 2nd element will be the actual ph
    # number. So, get that ph number
    elif len(phone_number) >= 2:
        phone_number = phone_number[1]
    # else, we will get the ph number. Grab it.
    else:
        phone_number = phone_number[0]

    # if we found the ph number (with/without country code), then remove that part from the actual value.
    # after removing the ph number, the remaining string might be the email address.
    possible_email_add = re.sub(phone_number_pattern, "", text).strip()

    # then return the ph number and the email address
    return phone_number, possible_email_add

patients_df['phone'] = patients_df["contact"].apply(lambda x: find_contact_details(x)).apply(lambda x:x[0])  # applying function
patients_df['email'] = patients_df["contact"].apply(lambda x: find_contact_details(x)).apply(lambda x:x[1])


# combine table treatments and treatments_cut 
treatments_df = pd.concat([treatments_df,treatments_cut_df])

# instead of different col for navodra and auranil single column is made  two rows will be made for each patient one for navodra other for auranil 
treatments_df = treatments_df.melt(id_vars=['given_name', 'surname' ,'hba1c_start', 'hba1c_end','hba1c_change'],var_name='type',value_name='dosage_range')
treatments_df = treatments_df[treatments_df['dosage_range'] != '-'] # remove rows that have - as dosage range  means patient not taking that particular medicine

treatments_df['dosage_start'] = treatments_df['dosage_range'].str.split('-').str.get(0) # seperate dosage_range of basis of hypthon 
treatments_df['dosage_end'] = treatments_df['dosage_range'].str.split('-').str.get(1)

treatments_df.drop(columns='dosage_range',inplace=True) # now no need for dosage range col as we have dosage_strt and end col

treatments_df['dosage_start'] = treatments_df['dosage_start'].str.replace('u','') # remove u from dosage_start and dosage_end
treatments_df['dosage_end'] = treatments_df['dosage_end'].str.replace('u','')

treatments_df['dosage_start'] = treatments_df['dosage_start'].astype('int') # change datatype of dosage_start and end to integer 
treatments_df['dosage_end'] = treatments_df['dosage_end'].astype('int')

treatments_df = treatments_df.merge(adverse_reactions_df, how ='left', on=['given_name','surname']) # merge adverse_reaction_df table apply left join 