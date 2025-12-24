import pandas as pd 
import numpy as np

# Web Scrapping is used when we have no other method to extract data from url no csv,tsv,excel,html file ..extracting data through api is also not possible so we do web scrapping 
# Web scraping in data analysis refers to the automated process of extracting data from websites using tools or scripts
import requests
from bs4 import BeautifulSoup # BeautifulSoup is a library that we use for web scrapping 

# requests.get('https://www.ambitionbox.com/list-of-companies?campaign=desktop_nav&page=1').text

# we will get response only when the url is not in robots.txt .....else acces denied .....in this case access denied will show 
#robots.txt is a public file placed at the root of a website (like https://example.com/robots.txt) that tells web crawlers (like Googlebot or scrapers) which parts of the site can or cannot be crawled.
# when we send request as such ...website thinks a bot is accessing for resource .. so if file written under robots.txt it will deny acces 
# If we try to pretend that accessing is done by humans via browser not by bot  i.e creating false illusion we can access data even if file is under robots.txt
# To do so we add a header 

headers={'User-Agent':'Mozilla/5.0 (Windows NT 6.3; Win 64 ; x64) Apple WeKit /537.36(KHTML , like Gecko) Chrome/80.0.3987.162 Safari/537.36'} # Use this header
webpage = requests.get('https://www.ambitionbox.com/list-of-companies?campaign=desktop_nav&page=1',headers=headers).text
soup=BeautifulSoup(webpage,'lxml') # soup is an object using this we can apply various functions of Beautifulsoup

soup.prettify() # correctly formats the data such that it can be easily understandable in html structure 

# print list of all companies 
soup.find_all('h2') # gives all content inside all h2 tags 
for i in soup.find_all('h2'):
    print(i.text)  # gives name of all companies 
    
# retrieve rating 
# rating is inside p tag and class=ratin
soup.find_all('p',class_='Rating')

#retreive reviews 
# reviews is inside a tag and class=review_count
soup.find_all('a',class_='review_count')

# retrieve type of company public or private
#type is under p tag and class=infoEntity
soup.find_all('p',class_='infoEntity')


####################Taking a new approach to retreive all above info  ########################3
# As there are 30 companies given in website and there are 30 main div .... single div for each company so we will select each div for each company in loop and will retreive info and will store in list 

company=soup.find_all('Div',class_='company_content_wrapper')

name=[] # empty list to store name of companies 
rating =[] # empty list to store rating of companies 
reviews=[] # company review
ctype=[] # company type
hq=[] # headquarter address
employees=[] # number of employees
old=[] # how old company is 

for i in company:
    name.append(i.find('h2').text.strip()) # h2 contains name of company 
    rating.append(i.find('p',class_='Rating')[0].text.strip()) # h2 contains name of company 
    reviews.append(i.find_all('a',class_='review_count').text.strip()) # retreiving reviews 
    ctype.append(i.find_all('p',class_='infoEntity')[0].text.strip()) # retreiving company type 
    hq.append(i.find_all('p',class_='infoEntity')[1].text.strip()) # retreiving headquarter address
    employees.append(i.find_all('p',class_='infoEntity')[2].text.strip()) # retreiving employees number  
    old.append(i.find_all('p',class_='infoEntity')[3].text.strip()) # retreiving age of company   
    
    
#now combine all these list and make a dataframe 
d={'Name ' : name , 'Rating ': rating , 'Reviews ' : reviews , 'Ctype ': ctype , 'Headquarter ': hq , 'Employees ': employees, 'Age ': old} # dictionary 
df=pd.DataFrame(d) # Dataframe 

    