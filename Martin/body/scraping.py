# import json
import requests
from bs4 import BeautifulSoup
import pandas as pd
import os
# import math

class ProductScraper():
    def __init__(self):
        self.search_url = "https://www.amazon.de/gp/bestsellers/boost/9418400031/ref=zg_bs_nav_3_9418398031"
        self.base_url = "https://www.amazon.de/"
    def scrape(self):
        # get page number
        response = requests.get(self.search_url, headers= {'authority': 'www.amazon.de', 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36'})
        soup = BeautifulSoup(response.text, 'html.parser')
        # s_pagenums = soup.find('div', attrs={'class':'pagnHy'})
        # page_num = int(s_pagenums.find('span', attrs={'class':'pagnDisabled'}).text)
        # print(page_num)
        #item_num = 100 #100

        # page_urls = soup.find_all('div', attrs={'class':'a-section a-spacing-none a-inline-block s-position-relative'})
        # page_sub_num = len(page_urls) #24 things

        # write csv headers
        if os.path.exists('result.csv'):
            os.remove('result.csv')
        columns=['Raking', 'Average Ratin', 'Description', 'Rating Count', 'Price']
        df = pd.DataFrame(columns = columns)
        df.to_csv('result.csv', mode='x', index=False, encoding='utf-8')

        items = []
        for num in range(50):
            print(num)
            new = {'Raking':'',
                'Average Ratin':'',
                'Description':'',
                'Rating Count':'',
                'Price':''
                }
            # Raking
            tmp = soup.find_all('span', attrs = {'class':'zg-badge-text'})
            print(tmp)
            if tmp[num] != None:
                new["Raking"] = tmp[num].text.strip()
            else:
                new["Raking"] = ''
            
            # Average Ratin
            tmp = soup.find_all('span', attrs = {'class':'a-icon-alt'})
            if tmp[num] != None:
                new["Average Ratin"] = tmp[num].text.strip()
            else:
                new["Average Ratin"] = ''
            
            # Description
            tmp = soup.find_all('span', attrs = {'class':'p13n-sc-truncate-desktop-type2 p13n-sc-truncated'})
            if tmp[num] != None:
                new["Description"] = tmp[num].text.strip()
            else:
                new["Description"] = ''

            # Ration Count
            tmp = soup.find_all('span', attrs = {'class':'a-size-small a-link-normal'})
            if tmp[num] != None:
                new["Ration Count"] = tmp[num].text.strip()
            else:
                new["Ration Count"] = ''
            
            # Price
            price_tmp = soup.find_all('span', attrs = {'class':'a-size-base a-color-price'})
            tmp = price_tmp.find('span', attrs = {'class':'p13n-sc-price'})
            if tmp != None:
                new["Price"] = tmp.text.strip()
            else:
                new["Price"] = ''
            
            items.append(new)

        df = pd.DataFrame(items, columns = columns)
        df.to_csv('result.csv', mode='a', header=False, index=False, encoding='utf-8')
        print('end')

if __name__ == '__main__':
    scraper = ProductScraper()
    scraper.scrape()