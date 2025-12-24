import pandas as pd
import numpy as np
import requests
from bs4 import BeautifulSoup

headers={'User-Agent':'Mozilla/5.0 (Windows NT 6.3; Win 64 ; x64) Apple WeKit /537.36(KHTML , like Gecko) Chrome/80.0.3987.162 Safari/537.36'} # Use this header
webpage = requests.get('https://www.flipkart.com/search?q=smartphones',headers=headers).text
soup=BeautifulSoup(webpage,'lxml') # soup is an object using this we can apply various functions of Beautifulsoup

smartphones=soup.find_all('div',class_='tUxRFH')

name=[] #names of smartphone
battery=[] # battery power 
processor = [] # processor type 
price = [] # price of phone 
Rating =[] # Rating of smartphone 
Display =[] # Display size  of smartphone
Camera = [] # Camer specs of smartphone
Ram = [] # Ram rom details 

for i in smartphones:
    name.append(i.find('div',class_='KzDlHZ').text.strip())
    price.append(i.find('div',class_='Nx9bqj _4b5DiR').text.strip())
    Ram.append(i.find_all('li',class_='J+igdf')[0].text.strip())
    Display.append(i.find_all('li',class_='J+igdf')[1].text.strip())
    Camera.append(i.find_all('li',class_='J+igdf')[2].text.strip())
    battery.append(i.find_all('li',class_='J+igdf')[3].text.strip())
    processor.append(i.find_all('li',class_='J+igdf')[4].text.strip())
    Rating.append(i.find('div',class_='XQDdHH').text.strip())
    

d={'Smartphone' : name , 'Ram/Rom ': Ram , 'Display ': Display ,'Camera ': Camera , 'Battery ': battery ,'Processor ': processor , 'Price ': price , 'Rating ': Rating}
df=pd.DataFrame(d) # Dataframe 
df.to_excel('Flipkart_smartphone.xlsx')
