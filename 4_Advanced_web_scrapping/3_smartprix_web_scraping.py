#  We want to scrape data from smartprix website about phones 
# we are not using beautiful soup because in website to acces all data we have to click load more then only rest smarphones are visible ...in single window some smarthphones are shown not all ...we have to click load more again and again to get more data 

import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

s = Service(r"D:\Chrome_Driver\chromedriver-win64\chromedriver.exe") # connetion with chrome 

driver = webdriver.Chrome(service = s)

driver.get('https://www.smartprix.com/mobiles') # url of smartprix website 
time.sleep(1)

driver.find_element(by=By.XPATH, value='//*[@id="app"]/main/aside/div/div[5]/div[2]/label[1]/input').click() # clicking on filter button 
time.sleep(1)

driver.find_element(by=By.XPATH, value='//*[@id="app"]/main/aside/div/div[5]/div[2]/label[2]/input').click() # clicking filter button 
time.sleep(2)

# we will have to click load more various times to get data so we are using loop 
old_height = driver.execute_script('return document.body.scrollHeight')
while True:

    driver.find_element(by=By.XPATH, value='//*[@id="app"]/main/div[1]/div[3]/div[3]').click() # clicking load more 
    time.sleep(1)

    new_height = driver.execute_script('return document.body.scrollHeight')

    print(old_height)
    print(new_height)

    if new_height == old_height:
        break

    old_height = new_height

html = driver.page_source

with open('smartprix.html','w',encoding='utf-8') as f: # making a new file in which all html file will be loaded 
    f.write(html)
