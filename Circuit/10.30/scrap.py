import selenium
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from bs4 import BeautifulSoup
import pandas as pd
import time
import os

options = Options()
options.headless = False
options.add_argument("--window-size=1920,1200")
driver = webdriver.Chrome(options=options, executable_path="chromedriver86.exe")
#chrome version 86

class PICScraper():
    def __init__(self):
        #self.clue = "Accountants and Auditors"
        #self.where = "NSW"
        self.resistor_url = "http://www.oneyac.net/search/product?categoryId=1208"
        self.capacitance_url = "http://www.oneyac.net/search/product?categoryId=1207"
        self.inductors_url = "http://www.oneyac.net/search/product?categoryId=1450"
        self.filter_url = "http://www.oneyac.net/search/product?categoryId=954"
        self.semiconductor_url = "http://www.oneyac.net/search/product?categoryId=1205"
        self.circuit_url = "http://www.oneyac.net/search/product?categoryId=1000"
        self.crystal_url = "http://www.oneyac.net/search/product?categoryId=1209"
        self.connector_url = "http://www.oneyac.net/search/product?categoryId=1102"
        self.protection_url = "http://www.oneyac.net/search/product?categoryId=1097"
        self.electronics_url = "http://www.oneyac.net/search/product?categoryId=1127"
        self.sensor_url = "http://www.oneyac.net/search/product?categoryId=958"
        self.optoelectronics_url = "http://www.oneyac.net/search/product?categoryId=965"
        self.switch_url = "http://www.oneyac.net/search/product?categoryId=1566"

        # self.page_url = "https://www.yellowpages.com.au/search/listings?clue=Accountants+%26+Auditors&eventType=pagination&locationClue=NSW&pageNumber={page_num}&referredBy=www.yellowpages.com.au"
    def scrape(self):
        # save_name = 'Resistor.csv'
        # sel_num = 1298
        # self.select_scrap(self.resistor_url, save_name, sel_num)

        # save_name = 'Capacitance.csv'
        # sel_num = 2928
        # self.select_scrap(self.capacitance_url, save_name, sel_num)

        # save_name = 'Inductors(transformers, magnetic components).csv'
        # sel_num = 215
        # self.select_scrap(self.inductors_url, save_name, sel_num)

        # save_name = 'Filter.csv'
        # sel_num = 28
        # self.select_scrap(self.filter_url, save_name, sel_num)

        save_name = 'Discrete Semiconductor.csv'
        sel_num = 690
        self.select_scrap(self.semiconductor_url, save_name, sel_num)

        save_name = 'Integrated Circuit.csv'
        sel_num = 473
        self.select_scrap(self.circuit_url, save_name, sel_num)

        # save_name = 'Crystal.csv'
        # sel_num = 1379
        # self.select_scrap(self.crystal_url, save_name, sel_num)

        save_name = 'Connector.csv'
        sel_num = 118
        self.select_scrap(self.connector_url, save_name, sel_num)

        # save_name = 'Circuit Protection.csv'
        # sel_num = 42
        # self.select_scrap(self.protection_url, save_name, sel_num)

        # save_name= 'Electornics.csv'
        # sel_num = 4
        # self.select_scrap(self.electronics_url, save_name, sel_num)

        # save_name = 'Sensor.csv'
        # sel_num = 18
        # self.select_scrap(self.sensor_url, save_name, sel_num)

        # save_name = 'Optoelectronics.csv'
        # sel_num = 53
        # self.select_scrap(self.optoelectronics_url, save_name, sel_num)

        # save_name = 'Switch(Relay).csv'
        # sel_num = 23
        # self.select_scrap(self.switch_url, save_name, sel_num)

    def select_scrap(self, base_url, filename, sel_num):
        driver.get(base_url)
        time.sleep(15)
        #driver.find_element_by_id("clue").send_keys(self.clue) # set clue
        #time.sleep(3)
        #driver.find_element_by_id("where").send_keys(self.where) # set where
        #time.sleep(3)
        #driver.find_element_by_xpath("//button[@class='button equilateral-button button-search']").click()
        #time.sleep(10)

        # from selenium.webdriver.support.ui import Select
        # select = Select(driver.find_element_by_xpath("//i[@class='iconfont icon-close']"))
        # select.select_by_index(2)
        # select.select_by_visible_text("text")
        # select.select_by_value(value)

        driver.find_element_by_xpath("//i[@class='iconfont icon-arr-t']").click()
        time.sleep(2)
        driver.find_element_by_id("list_pageNum").click()
        time.sleep(2)
        driver.find_element_by_xpath("//li[@data-num='100']").click()
        time.sleep(10)

        # save file
        if os.path.exists(filename):
            os.remove(filename)

        if filename == 'Resistor.csv':
            columns=['MPN', 'Manufacturer', 'Price', 'Inventory', 'Resistance', 'Power', 'Voltage', 'Tolerance', 'Capacitance', 'Package']
        
        if filename == 'Capacitance.csv':
            columns=['MPN', 'Manufacturer', 'Price', 'Inventory', 'Resistance', 'Inductance', 'Power', 'Voltage', 'Tolerance', 'Current Rating', 'Capacitance', 'Package']
        
        if filename == 'Inductors(transformers, magnetic components).csv':
            columns=['MPN', 'Manufacturer', 'Price', 'Inventory', 'Resistance', 'Inductance', 'Power', 'Tolerance', 'Current Rating', 'Capacitance', 'Package']
        
        if filename == 'Filter.csv':
            columns=['MPN', 'Manufacturer', 'Price', 'Inventory', 'Resistance', 'Inductance', 'Voltage', 'Tolerance', 'Current Rating', 'Capacitance', 'Package']
        
        if filename == 'Discrete Semiconductor.csv':
            columns=['MPN', 'Manufacturer', 'Price', 'Inventory', 'Power', 'Voltage', 'Tolerance', 'Current Rating', 'Capacitance', 'Package']

        if filename == 'Integrated Circuit.csv':
            columns=['MPN', 'Manufacturer', 'Price', 'Inventory', 'Resistance', 'Power', 'Voltage', 'Tolerance', 'Package']

        if filename == 'Crystal.csv':
            columns=['MPN', 'Manufacturer', 'Price', 'Inventory', 'Voltage', 'Tolerance', 'Package']

        if filename == 'Connector.csv':
            columns=['MPN', 'Manufacturer', 'Price', 'Inventory', 'Inductance', 'Voltage', 'Tolerance', 'Current Rating', 'Power', 'Package']

        if filename == 'Circuit Protection.csv':
            columns=['MPN', 'Manufacturer', 'Price', 'Inventory', 'Resistance', 'Power', 'Voltage', 'Tolerance', 'Current Rating', 'Capacitance', 'Package']

        if filename == 'Electornics.csv':
            columns=['MPN', 'Manufacturer', 'Price', 'Inventory', 'Voltage', 'Tolerance', 'Capacitance', 'Package']

        if filename == 'Sensor.csv':
            columns=['MPN', 'Manufacturer', 'Price', 'Inventory', 'Resistance', 'Inductance', 'Power', 'Voltage', 'Tolerance', 'Current Rating', 'Package']

        if filename == 'Optoelectronics.csv':
            columns=['MPN', 'Manufacturer', 'Price', 'Inventory', 'Power', 'Voltage', 'Tolerance', 'Current Rating', 'Package']

        if filename == 'Switch(Relay).csv':
            columns=['MPN', 'Manufacturer', 'Price', 'Inventory', 'Power', 'Voltage', 'Tolerance', 'Current Rating', 'Package']

        df = pd.DataFrame(columns = columns)
        df.to_csv(filename, mode='x', index=False, encoding='utf-8-sig')

        items = []
        for page_num in range(1, sel_num):
            print(page_num)
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            all_data = soup.find('tbody', attrs= {'id':'list_tbody_list'})
            
            for cell in all_data.find_all('tr', attrs = {'style':''}):

                # Resistor
                if filename == 'Resistor.csv':
                    new = {'MPN':'',
                    'Manufacturer':'',
                    'Price':'',
                    'Inventory':'',
                    'Resistance':'',
                    'Power':'',
                    'Voltage':'',
                    'Tolerance':'',
                    'Capacitance':'',
                    'Package':''
                    }

                # Capacitance
                if filename == 'Capacitance.csv':
                    new = {'MPN':'',
                    'Manufacturer':'',
                    'Price':'',
                    'Inventory':'',
                    'Resistance':'',
                    'Inductance':'',
                    'Power':'',
                    'Voltage':'',
                    'Tolerance':'',
                    'Current Rating':'',
                    'Capacitance':'',
                    'Package':''
                    }

                # Inductors(transformers, magnetic components)
                if filename == 'Inductors(transformers, magnetic components).csv':
                    new = {'MPN':'',
                    'Manufacturer':'',
                    'Price':'',
                    'Inventory':'',
                    'Resistance':'',
                    'Inductance':'',
                    'Power':'',
                    'Tolerance':'',
                    'Current Rating':'',
                    'Capacitance':'',
                    'Package':''
                    }

                # Filter
                if filename == 'Filter.csv':
                    new = {'MPN':'',
                    'Manufacturer':'',
                    'Price':'',
                    'Inventory':'',
                    'Resistance':'',
                    'Inductance':'',
                    'Tolerance':'',
                    'Current Rating':'',
                    'Capacitance':'',
                    'Package':''
                    }

                # Discrete Semiconductor
                if filename == 'Discrete Semiconductor.csv':
                    new = {'MPN':'',
                    'Manufacturer':'',
                    'Price':'',
                    'Inventory':'',
                    'Power':'',
                    'Voltage':'',
                    'Tolerance':'',
                    'Current Rating':'',
                    'Capacitance':'',
                    'Package':''
                    }

                # Integrated Circuit
                if filename == 'Integrated Circuit.csv':
                    new = {'MPN':'',
                    'Manufacturer':'',
                    'Price':'',
                    'Inventory':'',
                    'Resistance':'',
                    'Power':'',
                    'Voltage':'',
                    'Tolerance':'',
                    'Package':''
                    }

                # Crystal
                if filename == 'Crystal.csv':
                    new = {'MPN':'',
                    'Manufacturer':'',
                    'Price':'',
                    'Inventory':'',
                    'Voltage':'',
                    'Tolerance':'',
                    'Package':''
                    }

                # Connector
                if filename == 'Connector.csv':
                    new = {'MPN':'',
                    'Manufacturer':'',
                    'Price':'',
                    'Inventory':'',
                    'Inductance':'',
                    'Voltage':'',
                    'Tolerance':'',
                    'Current Rating':'',
                    'Power':'',
                    'Package':''
                    }

                # Circuit Protection
                if filename == 'Circuit Protection.csv':
                    new = {'MPN':'',
                    'Manufacturer':'',
                    'Price':'',
                    'Inventory':'',
                    'Resistance':'',
                    'Power':'',
                    'Voltage':'',
                    'Tolerance':'',
                    'Current Rating':'',
                    'Capacitance':'',
                    'Package':''
                    }

                # Electornics
                if filename == 'Electornics.csv':
                    new = {'MPN':'',
                    'Manufacturer':'',
                    'Price':'',
                    'Inventory':'',
                    'Voltage':'',
                    'Tolerance':'',
                    'Capacitance':'',
                    'Package':''
                    }

                # Sensor
                if filename == 'Sensor.csv':
                    new = {'MPN':'',
                    'Manufacturer':'',
                    'Price':'',
                    'Inventory':'',
                    'Resistance':'',
                    'Inductance':'',
                    'Power':'',
                    'Voltage':'',
                    'Tolerance':'',
                    'Current Rating':'',
                    'Package':''
                    }

                # Optoelectronics
                if filename == 'Optoelectronics.csv':
                    new = {'MPN':'',
                    'Manufacturer':'',
                    'Price':'',
                    'Inventory':'',
                    'Power':'',
                    'Voltage':'',
                    'Tolerance':'',
                    'Current Rating':'',
                    'Package':''
                    }

                # Switch(Relay)
                if filename == 'Switch(Relay).csv':
                    new = {'MPN':'',
                    'Manufacturer':'',
                    'Price':'',
                    'Inventory':'',
                    'Power':'',
                    'Voltage':'',
                    'Tolerance':'',
                    'Current Rating':'',
                    'Package':''
                    }

                # MPN 
                tmp = cell.find('a', attrs = {'class':'listPro_code preText'})
                if tmp != None:
                    new["MPN"] = tmp.text.strip()
                else:
                    new["MPN"] = ''
                
                # Manufacturer
                manu_tmp = cell.find('td', attrs = {'class':'js-fix-td3 js-nr-td'})
                tmp = manu_tmp.find('a', attrs = {'target':'_blank'})
                if tmp != None:
                    new["Manufacturer"] = tmp.text.strip()
                else:
                    new["Manufacturer"] = ''
                
                for index, td_item in enumerate(cell.find_all('td', attrs = {'class':'js-nr-td'}), start=1):
                
                # Price
                    if index == 5:
                        price_all = td_item.find("tbody")
                        if price_all != None:
                            price_tmp = ''
                            tmp_num = len(price_all.find_all('tr'))
                            for price_num ,price_sel in enumerate(price_all.find_all('tr'), start=1):

                                tmp = price_sel.find('td', attrs = {'class':'text-right'})
                                if tmp != None:
                                    new["Price"] = price_tmp + tmp.text.strip()[:-1] + ': '
                                    price_tmp = new["Price"]
                                else:
                                    new["Price"] = ''

                                tmp = price_sel.find('td', attrs = {'class':'text-left'})
                                if tmp != None:
                                    if tmp_num == price_num:
                                        new["Price"] = price_tmp + tmp.text.strip()
                                        price_tmp = new["Price"]
                                    else:
                                        new["Price"] = price_tmp + tmp.text.strip() + '\n'
                                        price_tmp = new["Price"]
                                else:
                                    new["Price"] = ''

                        else:
                            tmp = td_item.find("span")
                            if tmp != None:
                                new["Price"] = tmp.text.strip()
                            else:
                                new["Price"] = ''

                # Inventory
                    if index == 6:
                        invent_tmp = ''

                        tmp = td_item.find('span')
                        if tmp != None:
                            new["Inventory"] = 'In Stock: ' + tmp.text.strip() + '\n'
                            invent_tmp = new["Inventory"]
                        else:
                            new["Inventory"] = ''
                            invent_tmp = new["Inventory"]

                        tmp = td_item.find('button')
                        tmpa = td_item.find('a', attrs = {'class':'listPro_add'})
                        if tmp != None:
                            new["Inventory"] = invent_tmp + tmp.text.strip()
                            invent_tmp = new["Inventory"]
                        if tmpa != None:
                            new["Inventory"] = invent_tmp + tmpa.text.strip()
                            invent_tmp = new["Inventory"]
            
            # Resistor
                    if filename == 'Resistor.csv':
                    # Resistance
                        if index == 7:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Resistance"] = tmp.text.strip()
                            else:
                                new["Resistance"] = ''

                    # Power(W)
                        if index == 8:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Power"] = tmp.text.strip()
                            else:
                                new["Power"] = ''

                    # Voltage
                        if index == 9:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Voltage"] = tmp.text.strip()
                            else:
                                new["Voltage"] = ''

                    # Tolerance
                        if index == 10:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Tolerance"] = tmp.text.strip()
                            else:
                                new["Tolerance"] = ''
                        
                    # Capacitance
                        if index == 11:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Capacitance"] = tmp.text.strip()
                            else:
                                new["Capacitance"] = ''

                    # Package
                        if index == 12:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Package"] = tmp.text.strip()
                            else:
                                new["Package"] = ''
                        # print(new["Package"])

            # Capacitance
                    if filename == 'Capacitance.csv':

                    # Resistance
                        if index ==7:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Resistance"] = tmp.text.strip()
                            else:
                                new["Resistance"] = ''

                    # Inductance
                        if index ==8:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Inductance"] = tmp.text.strip()
                            else:
                                new["Inductance"] = ''

                    # Power(W)
                        if index == 9:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Power"] = tmp.text.strip()
                            else:
                                new["Power"] = ''

                    # Voltage
                        if index == 10:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Voltage"] = tmp.text.strip()
                            else:
                                new["Voltage"] = ''

                    # Tolerance
                        if index == 11:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Tolerance"] = tmp.text.strip()
                            else:
                                new["Tolerance"] = ''
                        
                    # Current Rating
                        if index == 12:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Current Rating"] = tmp.text.strip()
                            else:
                                new["Current Rating"] = ''
                    
                    # Capacitance
                        if index == 13:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Capacitance"] = tmp.text.strip()
                            else:
                                new["Capacitance"] = ''

                    # Package
                        if index == 14:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Package"] = tmp.text.strip()
                            else:
                                new["Package"] = ''

            # Inductors(transformers, magnetic components)
                    if filename == 'Inductors(transformers, magnetic components).csv':
                    # Resistance
                        if index ==7:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Resistance"] = tmp.text.strip()
                            else:
                                new["Resistance"] = ''

                    # Inductance
                        if index ==8:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Inductance"] = tmp.text.strip()
                            else:
                                new["Inductance"] = ''

                    # Power(W)
                        if index == 9:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Power"] = tmp.text.strip()
                            else:
                                new["Power"] = ''

                    # Tolerance
                        if index == 10:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Tolerance"] = tmp.text.strip()
                            else:
                                new["Tolerance"] = ''
                        
                    # Current Rating
                        if index == 11:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Current Rating"] = tmp.text.strip()
                            else:
                                new["Current Rating"] = ''
                    
                    # Capacitance
                        if index == 12:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Capacitance"] = tmp.text.strip()
                            else:
                                new["Capacitance"] = ''

                    # Package
                        if index == 13:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Package"] = tmp.text.strip()
                            else:
                                new["Package"] = ''

            # Filter
                    if filename == 'Filter.csv':
                    # Resistance
                        if index ==7:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Resistance"] = tmp.text.strip()
                            else:
                                new["Resistance"] = ''

                    # Inductance
                        if index ==8:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Inductance"] = tmp.text.strip()
                            else:
                                new["Inductance"] = ''

                    # Voltage
                        if index == 9:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Voltage"] = tmp.text.strip()
                            else:
                                new["Voltage"] = ''

                    # Tolerance
                        if index == 10:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Tolerance"] = tmp.text.strip()
                            else:
                                new["Tolerance"] = ''
                        
                    # Current Rating
                        if index == 11:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Current Rating"] = tmp.text.strip()
                            else:
                                new["Current Rating"] = ''
                    
                    # Capacitance
                        if index == 12:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Capacitance"] = tmp.text.strip()
                            else:
                                new["Capacitance"] = ''

                    # Package
                        if index == 13:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Package"] = tmp.text.strip()
                            else:
                                new["Package"] = ''

            # Discrete Semiconductor
                    if filename == 'Discrete Semiconductor.csv':

                    # Power(W)
                        if index == 7:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Power"] = tmp.text.strip()
                            else:
                                new["Power"] = ''

                    # Voltage
                        if index == 8:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Voltage"] = tmp.text.strip()
                            else:
                                new["Voltage"] = ''

                    # Tolerance
                        if index == 9:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Tolerance"] = tmp.text.strip()
                            else:
                                new["Tolerance"] = ''
                        
                    # Current Rating
                        if index == 10:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Current Rating"] = tmp.text.strip()
                            else:
                                new["Current Rating"] = ''
                    
                    # Capacitance
                        if index == 11:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Capacitance"] = tmp.text.strip()
                            else:
                                new["Capacitance"] = ''

                    # Package
                        if index == 12:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Package"] = tmp.text.strip()
                            else:
                                new["Package"] = ''

            # Integrated Circuit
                    if filename == 'Integrated Circuit.csv':
                    # Resistance
                        if index ==7:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Resistance"] = tmp.text.strip()
                            else:
                                new["Resistance"] = ''

                    # Power(W)
                        if index == 8:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Power"] = tmp.text.strip()
                            else:
                                new["Power"] = ''

                    # Voltage
                        if index == 9:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Voltage"] = tmp.text.strip()
                            else:
                                new["Voltage"] = ''

                    # Tolerance
                        if index == 10:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Tolerance"] = tmp.text.strip()
                            else:
                                new["Tolerance"] = ''

                    # Package
                        if index == 11:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Package"] = tmp.text.strip()
                            else:
                                new["Package"] = ''

            # Crystal
                    if filename == 'Crystal.csv':
                    # Voltage
                        if index == 7:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Voltage"] = tmp.text.strip()
                            else:
                                new["Voltage"] = ''

                    # Tolerance
                        if index == 8:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Tolerance"] = tmp.text.strip()
                            else:
                                new["Tolerance"] = ''

                    # Package
                        if index == 9:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Package"] = tmp.text.strip()
                            else:
                                new["Package"] = ''

            # Connector
                    if filename == 'Connector.csv':
                    # Inductance
                        if index ==7:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Inductance"] = tmp.text.strip()
                            else:
                                new["Inductance"] = ''

                    # Voltage
                        if index == 8:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Voltage"] = tmp.text.strip()
                            else:
                                new["Voltage"] = ''

                    # Tolerance
                        if index == 9:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Tolerance"] = tmp.text.strip()
                            else:
                                new["Tolerance"] = ''
                        
                    # Current Rating
                        if index == 10:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Current Rating"] = tmp.text.strip()
                            else:
                                new["Current Rating"] = ''
                    
                    # Power(W)
                        if index == 11:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Power"] = tmp.text.strip()
                            else:
                                new["Power"] = ''

                    # Package
                        if index == 12:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Package"] = tmp.text.strip()
                            else:
                                new["Package"] = ''

            # Circuit Protection
                    if filename == 'Circuit Protection.csv':
                    # Resistance
                        if index ==7:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Resistance"] = tmp.text.strip()
                            else:
                                new["Resistance"] = ''

                    # Power(W)
                        if index == 8:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Power"] = tmp.text.strip()
                            else:
                                new["Power"] = ''

                    # Voltage
                        if index == 9:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Voltage"] = tmp.text.strip()
                            else:
                                new["Voltage"] = ''

                    # Tolerance
                        if index == 10:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Tolerance"] = tmp.text.strip()
                            else:
                                new["Tolerance"] = ''
                        
                    # Current Rating
                        if index == 11:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Current Rating"] = tmp.text.strip()
                            else:
                                new["Current Rating"] = ''
                    
                    # Capacitance
                        if index == 12:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Capacitance"] = tmp.text.strip()
                            else:
                                new["Capacitance"] = ''

                    # Package
                        if index == 13:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Package"] = tmp.text.strip()
                            else:
                                new["Package"] = ''

            # Electornics
                    if filename == 'Electornics.csv':
                    # Voltage
                        if index == 7:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Voltage"] = tmp.text.strip()
                            else:
                                new["Voltage"] = ''

                    # Tolerance
                        if index == 8:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Tolerance"] = tmp.text.strip()
                            else:
                                new["Tolerance"] = ''
                    
                    # Capacitance
                        if index == 9:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Capacitance"] = tmp.text.strip()
                            else:
                                new["Capacitance"] = ''

                    # Package
                        if index == 10:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Package"] = tmp.text.strip()
                            else:
                                new["Package"] = ''

            # Sensor
                    if filename == 'Sensor.csv':
                    # Resistance
                        if index ==7:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Resistance"] = tmp.text.strip()
                            else:
                                new["Resistance"] = ''

                    # Inductance
                        if index ==8:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Inductance"] = tmp.text.strip()
                            else:
                                new["Inductance"] = ''

                    # Power(W)
                        if index == 9:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Power"] = tmp.text.strip()
                            else:
                                new["Power"] = ''

                    # Voltage
                        if index == 10:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Voltage"] = tmp.text.strip()
                            else:
                                new["Voltage"] = ''

                    # Tolerance
                        if index == 11:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Tolerance"] = tmp.text.strip()
                            else:
                                new["Tolerance"] = ''
                        
                    # Current Rating
                        if index == 12:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Current Rating"] = tmp.text.strip()
                            else:
                                new["Current Rating"] = ''
                    
                    # Package
                        if index == 13:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Package"] = tmp.text.strip()
                            else:
                                new["Package"] = ''

            # Optoelectronics
                    if filename == 'Optoelectronics.csv':

                    # Power(W)
                        if index == 7:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Power"] = tmp.text.strip()
                            else:
                                new["Power"] = ''

                    # Voltage
                        if index == 8:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Voltage"] = tmp.text.strip()
                            else:
                                new["Voltage"] = ''

                    # Tolerance
                        if index == 9:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Tolerance"] = tmp.text.strip()
                            else:
                                new["Tolerance"] = ''
                        
                    # Current Rating
                        if index == 10:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Current Rating"] = tmp.text.strip()
                            else:
                                new["Current Rating"] = ''

                    # Package
                        if index == 11:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Package"] = tmp.text.strip()
                            else:
                                new["Package"] = ''

            # Switch(Relay)
                    if filename == 'Switch(Relay).csv':
                    # Power(W)
                        if index == 7:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Power"] = tmp.text.strip()
                            else:
                                new["Power"] = ''

                    # Voltage
                        if index == 8:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Voltage"] = tmp.text.strip()
                            else:
                                new["Voltage"] = ''

                    # Tolerance
                        if index == 9:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Tolerance"] = tmp.text.strip()
                            else:
                                new["Tolerance"] = ''
                        
                    # Current Rating
                        if index == 10:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Current Rating"] = tmp.text.strip()
                            else:
                                new["Current Rating"] = ''

                    # Package
                        if index == 11:
                            tmp = td_item.find('div', attrs = {'class':'listPro_tdCon'})
                            if tmp != None:
                                new["Package"] = tmp.text.strip()
                            else:
                                new["Package"] = ''

            # footer
                items.append(new)

                # next_num = str(page_num)
            driver.find_element_by_xpath("//span[@id='list_page_next']").click()
            time.sleep(12)
            # if page_num >= 33:
            #     time.sleep(5)
        
            df = pd.DataFrame(items, columns = columns)
            df.to_csv(filename, mode='a', header=False, index=False, encoding='utf-8-sig')
            items = []

if __name__ == '__main__':
    scraper = PICScraper()
    scraper.scrape()
