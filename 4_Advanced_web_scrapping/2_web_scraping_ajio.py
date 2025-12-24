
# We use selenium to scrape data from dynamic website where beautiful soup cant retrieve data easily 
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
 
s = Service(r"D:\Chrome_Driver\chromedriver-win64\chromedriver.exe")
driver=webdriver.Chrome(service = s) # connecting with chrome 
time.sleep(5)

driver.get('https://www.ajio.com/search/?text=backpacks') # url link of ajio website 
time.sleep(4)

old_height = driver.execute_script('return document.body.scrollHeight') # gives the scroll height as we want to go till bottom of webpage 
# every time we reach to end of window html loads more of window //content so how to know when to stop scrolling 

counter = 1 # tracks number of scrolling 
while True:


    driver.execute_script('window.scrollTo(0,document.body.scrollHeight)')
    time.sleep(2)

    new_height = driver.execute_script('return document.body.scrollHeight')

    print(counter)
    counter += 1
    print(old_height)
    print(new_height)

    if new_height == old_height: # when no new data is left to scroll... both height will become equal all products will get loaded 
        break

    old_height = new_height
    
html=driver.page_source # html file of whole page (window)  ... ajio backpack 

with open('ajio.html','w',encoding='utf-8') as f: # making a new file in which all html file will be loaded 
    f.write(html)
