# Base
import os
import time
import numpy as np
import pandas as pd
from IPython.display import clear_output

# Selenium
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By

# Saves page source and opens as filedata
def source_txt(driver):
    web = open('source.txt','w')
    web.write(driver.page_source)
    web.close()
    return(open('source.txt','r').read())

# Stars that did not work
def wait_for_page_load(driver, timeout=30):
        old_page = driver.find_element_by_tag_name('html')
        yield
        WebDriverWait(driver, timeout).until(staleness_of(old_page))

########## CODE ##########

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
df = pd.read_csv('north.txt', names = ['star'])

if 'raw' not in os.listdir('.'):
    os.mkdir('raw')
if 'data' not in os.listdir('.'):
    os.mkdir('data')

driver.get('http://archives.ia2.inaf.it/tng/')
time.sleep(10)

txt_files = []

for s, star in enumerate(df['star']):

    if s >= 0:

        print(s, star)

        # Date
        date = '2025-08-21-'
        
        Select(driver.find_element(By.ID, "__BVID__80")).select_by_visible_text("HARPN") # HARPN spectra
        driver.find_element(By.ID, "__BVID__45").clear() # 1d spectra from A mirror
        driver.find_element(By.ID, "__BVID__45").send_keys('s1d_A') # 1d spectra from A mirror  
        driver.find_element(By.ID, '__BVID__39').clear() # Clear name resolver
        driver.find_element(By.ID, '__BVID__39').send_keys(star + '\n') # Type star's id
        
        time.sleep(10) # 4 sec to resolve the star

        # Check if the object was found
        filedata = driver.page_source

        if filedata.find('Object not found') != -1:
            
            print(s, star + "s coordinates not found :(")
            w = open('results.txt', 'a+')
            w.write(str(s) + ',' + star + ',no,0\n')
            w.close()

        else:
            
            driver.find_element(By.ID, '__BVID__44').clear() # Clear radius (arcmin)
            driver.find_element(By.ID, '__BVID__44').send_keys('3') # Set radius to 3 arcmin
            driver.find_element(By.ID, "search-btn").click() # Search
            
            time.sleep(30)
            
            filedata = driver.page_source
            
            if 'Total results: 0' in filedata:
                
                print(s, star + ' does not have spectra :(') # Star's spectra not found
                
                w = open('results.txt', 'a+')
                w.write(str(s) + ',' + star + ',no,0\n')
                w.close()

            else:

                print(s, star + ' has spectra :)') # Star's spectra not found

                driver.find_element(By.ID, 'download-dropdown').click() # Download dropdown
                time.sleep(1)
                driver.find_element(By.ID, "create-csv").click()

                filedata = driver.page_source

                # Primeira rodada
                if len(txt_files) == 0:
                
                    while date not in filedata:
                        time.sleep(0.5)
                        filedata = driver.page_source
    
                    filedata = filedata[filedata.find(date):]
                    txt_file = filedata[:filedata.find('.txt')+4] # Name of the txt file
                    txt_files.append(txt_file)

                # Próximas rodadas
                else:

                    while filedata.count(date) < (len(txt_files) + 1)*3:
                        time.sleep(0.5)
                        filedata = driver.page_source

                    filedata = filedata[filedata.find(date):]
                    txt_file = filedata[:filedata.find('.txt')+4] # Name of the txt file
                    txt_files.append(txt_file) 
                    
                driver.find_element(By.ID, 'files-menu').click() # Opens menu with the name of the .txt file to download
                time.sleep(3)
                driver.find_element(By.LINK_TEXT, txt_file).click() # Downloads the txt file containing links to use with wget

                while txt_file not in os.listdir('/home/ecostalmeida/Downloads'):
                    time.sleep(0.5)

                # links = pd.read_csv('/home/usuario/Downloads/' + txt_file, names = ['link'], header = None)
                links = pd.read_csv('/home/ecostalmeida/Downloads/' + txt_file)
                links = links[links['policy'] == 'FREE'].reset_index(drop = True)
                
                print(star + ' contains ' + str(len(links)) + ' spectra') # Number of spectra found and downloaded
                
                w = open('results.txt', 'a+')
                w.write(str(s) + ',' + star + ',yes,' + str(len(links)) + '\n')
                w.close()
                
                if len(links) != 0:

                    if star.replace(' ', '') not in os.listdir('raw'):
                        os.system('mkdir raw/' + star.replace(' ', '')) # Creates the star's folder inside raw
            
                    if star.replace(' ', '') not in os.listdir('data'):
                        os.system('mkdir data/' + star.replace(' ', '')) # Creates the star's folder inside data

                    for link in links['file_url']:
                        os.system('wget ' + link) # Downloads the spectrum
                        time.sleep(5) # 5 sec to download
                        clear_output(wait = False)
                        os.system('gunzip ' + link[38:]) # Unzip the spectrum
                        os.system('cp ' + link[38:-3] + ' raw/' + star.replace(' ', '') + '/' + link[38:-3]) # Creates a copy (raw)
                        os.system('mv ' + link[38:-3] + ' data/' + star.replace(' ', '') + '/' + link[38:-3]) # Moves to data
                        
                os.system('rm /home/ecostalmeida/Downloads/' + txt_file) # Remove download txt file