# import json
import requests
from bs4 import BeautifulSoup
import pandas as pd
import os
# import math

class ProductScraper():
    def __init__(self):
        self.allsearch_url = "https://www.societyoflifestyle.com/category-gourmet/page-"
        self.base_url = "https://www.societyoflifestyle.com/"
    def scrape(self):
        # get page number
        response = requests.get(self.allsearch_url, headers= {'authority': 'www.google.com', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4183.121 Safari/537.36'})
        soup = BeautifulSoup(response.text, 'html.parser')
        page_num = 5
        print(page_num)
        #item_num = 100 #100

        page_urls = soup.find_all('div', attrs={'class':'item product-item'})
        page_sub_num = len(page_urls) #40 things

        # write csv headers
        if os.path.exists('result.csv'):
            os.remove('result.csv')
        columns=['Item no.', 'Model', 'Type', 'Material', 'EAN']
        df = pd.DataFrame(columns = columns)
        df.to_csv('result.csv', mode='x', index=False, encoding='utf-8')

        for page in range(page_sub_num): #page_num+1
            items = self.scrape_page(page_urls, page)
            ## save datas in csv
            df = pd.DataFrame(items, columns = columns)
            df.to_csv('result.csv', mode='a', header=False, index=False, encoding='utf-8')
        print('end')

    def scrape_page(self, page_urls, num):
        items = []
        page_url = page_urls[num].find('a').attrs['href']
        page_url = 'https://www.societyoflifestyle.com/' + page_url
        response = requests.get(page_url, headers= {'authority': 'www.google.com', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4183.121 Safari/537.36'})
        soup = BeautifulSoup(response.text, 'html.parser')
        new = {'Item no.':'',
                'Model':'',
                'Type':'',
                'EAN':''
                }

        # Header
        tmpper = soup.find_all('div', attrs = {'class':'col-8'})
        tmp = tmpper[1]
        if tmp != None:
            new["Item no."] = tmp.text.strip()
            print(new["Item no."])
        
        # Rating
        tmp = soup.find('span', attrs = {'id':'acrCustomerReviewText'})
        if tmp != None:
            new["Rating"] = tmp.text.strip()
        else:
            new["Rating"] = ''
        
        # Price
        tmp = soup.find('div', attrs = {'id':'price'})
        if tmp != None:
            tmp = tmp.find_all('span')
            tmp_length = len(tmp)
            string_price = ''
            for i in range(tmp_length):
                if tmp[i] != None:
                    string_price += tmp[i].text.strip() + '  '
            new["Price"] = string_price
        else:
            new["Price"] = ''
        
        # Attribute_Size
        tmp = soup.find('div', attrs = {'id':'variation_size_name'})
        if tmp != None:
            tmp = tmp.find_all('span', attrs = {'class':'a-size-base'})
            tmp_length = len(tmp)
            string_size = ''
            for i in range(tmp_length):
                string_size += tmp[i].text.strip() + ', '
            new["Attribute_Size"] = string_size
        else:
            new["Attribute_Size"] = ''
        
        # Attribute_Color
        tmp = soup.find('div', attrs = {'id':'variation_color_name'})
        if tmp != None:
            if tmp.find('img') != None:
                tmp = tmp.find_all('img', attrs = {'class':'imgSwatch'})
                tmp_length = len(tmp)
                string_color = ''
                for i in range(tmp_length):
                    string_color += tmp[i].attrs['alt'] + ', '
                new["Attribute_Color"] = string_color
            elif tmp.find('span', attrs = {'class':'selection'}) != None:
                new["Attribute_Color"] = tmp.find('span', attrs = {'class':'selection'}).text.strip()
        else:
            new["Attribute_Color"] = ''
        
        # Attribute_Style
        tmp = soup.find('div', attrs = {'id':'variation_style_name'})
        if tmp != None:
            tmp = tmp.find_all('span', attrs = {'class':'a-size-base'})
            tmp_length = len(tmp)
            string_style = ''
            for i in range(tmp_length):
                string_style += tmp[i].text.strip() + ', '
            new["Attribute_Style"] = string_style
        else:
            new["Attribute_Style"] = ''

        # Description
        tmp = soup.find('div', attrs = {'id':'feature-bullets'})
        if tmp != None:
            tmp = tmp.find_all('span', attrs = {'class':'a-list-item'})
            tmp_length = len(tmp)
            string_description = ''
            for i in range(tmp_length):
                string_description += '-' + tmp[i].text.strip() + '\n'
            new["Description"] = string_description
        else:
            new["Description"] = ''
        items.append(new)
        return items

if __name__ == '__main__':
    scraper = ProductScraper()
    scraper.scrape()