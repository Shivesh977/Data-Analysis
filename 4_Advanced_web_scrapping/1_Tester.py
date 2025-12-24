# import pandas as pd
# import numpy as np


# # we will user selenium to work as a tester 
# # we will perform 
# # open google.com
# # search campusx
# # learnwith.campusx.in
# # dsmp course page

# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# import time

# ######################################################## HOW TESTER TESTS THE WEBSITE ########################################################
# s = Service(r"D:\Chrome_Driver\chromedriver-win64\chromedriver.exe")
# driver=webdriver.Chrome(service = s) # connecting with chrome 

# ######################## open google .com ###########################
# driver.get('https://www.google.com/') # opens google.com 
# time.sleep(2) # creating a delay for 2 seconds

# ####################  search campusx automatically  in input box #####################

# # fetch search input box using xpath 
# user_input = driver.find_element(by=By.XPATH, value='//*[@id="APjFqb"]') # xpath of search box 
# user_input.send_keys('Campusx') # search for campusx in search box 
# time.sleep(10)

# ######################## Pressing enter key ###############
# user_input.send_keys(Keys.ENTER) # after writting campusx in search box enter key is pressed 
# time.sleep(10)

# ################# Open campusx website  from avialable website links given by google after searching for campusx ################
# # copy xpath of campusx website 
# link=driver.find_element(by=By.XPATH,value='//*[@id="rso"]/div[1]/div/div/div/div/div/div/div/div[1]/div/span/a/h3')
# link.click()
# time.sleep(10)

# ################################## open join the program ##############
# link2=driver.find_element(by=By.XPATH,value='//*[@id="1698390585510d"]/div/div[1]/div/div/div/div[1]/div/div/div[2]/button')
# link2.click()
# time.sleep(2)

# # similarly tester tests how websites handles the user inputs ...creating a false scenario as such that user is accessing the website 
# ############################################################################################################################################

import pandas as pd
import numpy as np


df=pd.read_excel(r"C:\Users\DELL\OneDrive\Desktop\nitj.xlsx")
print(df['CGPA'].sort_values(ascending=False))
print(df[df['CGPA']>=9.5])

