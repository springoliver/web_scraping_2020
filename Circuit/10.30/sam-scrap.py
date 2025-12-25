import selenium
import os
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = Options()
options.headless = False
options.add_argument("--window-size=1920,1200")

driver = webdriver.Chrome(options=options, executable_path="chromedriver.exe")
#chrome version 84

import openpyxl

wrkb = openpyxl.load_workbook('Lists to be scraped in YellowPages.xlsx') 
ws = wrkb.worksheets[1]

class CompanyScraper():
    def __init__(self):
        #self.clue = "Accountants and Auditors"
        #self.where = "NSW"
        self.base_url = "https://www.yellowpages.com.au/"
        self.page_url = "https://www.yellowpages.com.au/search/listings?clue=Accountants+%26+Auditors&eventType=pagination&locationClue=NSW&pageNumber={page_num}&referredBy=www.yellowpages.com.au"
    def scrape(self):
        driver.get(self.base_url)
        time.sleep(120)
        #driver.find_element_by_id("clue").send_keys(self.clue) # set clue
        #time.sleep(3)
        #driver.find_element_by_id("where").send_keys(self.where) # set where
        #time.sleep(3)
        #driver.find_element_by_xpath("//button[@class='button equilateral-button button-search']").click()
        #time.sleep(10)
        for page_num in range(2, 30):
            print(page_num)
            page_url = self.page_url.format(page_num = page_num)
            driver.get(page_url)
            time.sleep(10)
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            for cell in soup.find_all('div', attrs = {'class':'cell in-area-cell find-show-more-trial middle-cell'}):
                new = []
                tmp = cell.find('h2').find('a')
                name = tmp.text.strip()
                source_url = self.base_url + tmp.attrs['href']
                temp = cell.find('p', attrs={'class':'listing-address mappable-address mappable-address-with-poi'})
                if temp == None:
                    address = ""
                else:                
                    temp = temp.text.strip().split(",")
                    address = temp[0]
                temp = cell.find('p', attrs={'class':'listing-heading'}).find('a').text.strip()
                temp = temp.replace("Accountants & Auditors - ","")
                temp = temp.split(" ")
                suburb = temp[0].replace(",","")
                state = temp[1]
                postcode = temp[2]
                temp = cell.find('a', attrs={'class':'click-to-call contact contact-preferred contact-phone'})
                if temp == None:
                    temp = cell.find('a', attrs={'class':'click-to-call contact contact-preferred contact-mobile'})
                    if temp ==None:
                        phone = ""
                    else:
                        phone = temp.attrs['href'].split(":")[1]
                else:
                    phone = temp.attrs['href'].split(":")[1]
                temp = cell.find('a', attrs={'class':'contact contact-main contact-email'})
                if temp == None:
                    email = ""
                else:
                    email = temp.attrs['data-email']
                temp = cell.find('a', attrs={'class':'contact contact-main contact-url'})
                if temp == None:
                    website = ""
                else:
                    website = temp.attrs['href']
                new = [name,address,suburb,state,postcode,phone,email,website,source_url]
                print(new)

            #for pagination in soup.find_all('a', attrs={'class':'pagination navigation'}):
                #if pagination.text.strip() == "Next »":
                    #self.page_url = self.base_url + pagination.attrs['href']
                
                ws.append(new)
                wrkb.save('Lists to be scraped in YellowPages.xlsx')

if __name__ == '__main__':
    scraper = CompanyScraper()
    scraper.scrape()
