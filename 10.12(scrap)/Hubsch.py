import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import pandas as pd
import openpyxl
from openpyxl import Workbook
import os

def down_image(item_no, image_url, image_path):
    item_no_str = str(item_no)
    if item_no_str in countDict:
        countDict[item_no_str] += 1
    else:
        countDict[item_no_str] = 1

    response = requests.get(image_url)
    file = open(image_path + "/" + str(countDict[item_no_str]) + ".jpg", "wb")
    file.write(response.content)
    file.close()

def download_images(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    elem = soup.find('th', class_='woocommerce-product-attributes-item__label')
    if elem == None:
        item_no = "None"
    else:
        item_no = soup.find('td', class_='woocommerce-product-attributes-item__value').text

    if item_no == "None":
        return

    item_no = item_no.replace(" ", "")
    item_no_str = str(item_no)
    image_path = directory_path + "/" + item_no_str
    isdir = os.path.isdir(image_path)
    if isdir == True:
        return
    else:
        os.mkdir(image_path)

    image_tags = soup.findAll('div', class_='woocommerce-product-gallery__image')
    for image_tag in image_tags:
        image_link = image_tag.find('a')
        image_url = image_link['href']
        down_image(item_no, image_url, image_path)

# make root directory to store image
directory = "sheets"
parent_dir = "F:/pythonProject38/"
directory_path = os.path.join(parent_dir, directory)
isdir = os.path.isdir(directory_path)
if isdir == False:
    os.mkdir(directory_path)

def get_page_url(model_info):
    url_link = model_info.replace(", ", "-")
    url_link = url_link.replace("/", "-")
    url_link = url_link.replace(" ", "-")
    url_link = url_link.lower()
    url_link = "https://hubsch-interior.com/en/product/" + url_link
    return url_link

def make_url_set(max_row):
    wrkb = openpyxl.load_workbook('Hubsch.xlsx')
    ws = wrkb.worksheets[1]

    url_set = set()
    for row in range(2, max_row):
        # get Model information
        cell_obj = ws.cell(row=row, column=5)
        model_info = cell_obj.value
        url = get_page_url(model_info)
        url_set.add(url)

def insert_set_to_excel(url_set):
    book = Workbook()
    sheet = book.active

    row = 1
    for url in url_set:
        cell = 'A'+str(row)
        sheet[cell] = url
        row = row + 1
    book.save("url_set.xlsx")

# open excel file
wrkb = openpyxl.load_workbook('url_set.xlsx')
ws = wrkb.worksheets[0]

countDict = {}

class ImageScraper():
    def __init__(self):
        pass
    def scrape(self):
        # 101102 redownload------------
        max_row = 1201
        # url_set = make_url_set(max_row)
        # insert_set_to_excel(url_set)

        for row in range(1, max_row):
            cell_obj = ws.cell(row=row, column=1)
            temp_url = cell_obj.value
            print(row)
            for no in range(1, 5):
                if no > 1:
                    url = temp_url + "-" + str(no)
                else:
                    url = temp_url

                download_images(url)

if __name__ == '__main__':
    scraper = ImageScraper()
    scraper.scrape()
