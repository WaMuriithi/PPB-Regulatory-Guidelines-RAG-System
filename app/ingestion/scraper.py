from selenium import webdriver 
from selenium.webdriver.common.by import By 
from selenium.webdriver.chrome.service import Service 
from selenium.webdriver.chrome.options import Options 
from selenium.webdriver.support.ui import WebDriverWait 
from selenium.webdriver.support import expected_conditions as EC 
from selenium.common.exceptions import TimeoutException,NoSuchElementException
import requests, os, re 
from pathlib import Path

# Variables
DRIVER_PATH = r"C:\chromedriver-win64\chromedriver.exe"
BASE_URL = 'https://web.pharmacyboardkenya.org/downloads/guidelines/'
DOWNLOAD_DIR = "data/raw_pdfs"

# Create downloads directory
path = Path("data/raw_pdfs")
path.mkdir(parents=True, exist_ok=True)

# Chrome options
chrome_options = Options()
chrome_options.add_argument("--disable-notifications")

# Scrape and download guidelines
def scrape_download():
    service = Service(executable_path=DRIVER_PATH)
    driver = webdriver.Chrome(service=service, options=chrome_options)
    wait = WebDriverWait(driver, 30)

    pdf_links = []
    filenames = []

    try:
        # Load base URL
        driver.get(BASE_URL)
        page = 1

        while True:
            print(f"--Scrapping page {page}--")
            try:
                download_buttons = wait.until(EC.presence_of_all_elements_located((
                    By.XPATH, "//a[contains(@class, 'wpdm-download-link')]")))
            except TimeoutException:
                # Refresh page to take care of site throttling
                print(f"--Refreshing {page}--")
                driver.refresh()
                try:
                    download_buttons = wait.until(EC.presence_of_all_elements_located((
                    By.XPATH, "//a[contains(@class, 'wpdm-download-link')]"))) 
                except TimeoutException:
                    print(f"Scrapped last page or connection problem: {page}")
                    break

            # Process links
            links = [link.get_attribute('data-downloadurl') for link in 
                                            download_buttons]
            for link in links:
                if link:
                    pdf_links.append(link)
                    match = re.search(r'download/([^/]+)', link)
                    if match:
                        slug = match.group(1)
                        filename = os.path.join(DOWNLOAD_DIR, 
                                                f"{slug.replace('-', '_')}.pdf")
                        filenames.append(filename)
                        # Download documents
                        if not os.path.exists(filename):
                            print(f"--Downloading {slug}")
                            try:
                                # Download document headers first
                                r = requests.get(link, stream=True, timeout=15)
                                # Check the Content-Type header
                                content_type = r.headers.get('Content-Type', '')
                                if 'application/pdf' in content_type:
                                    with open(filename, 'wb') as f:
                                        # Write chunks for improved speed
                                        for chunk in r.iter_content(
                                                                chunk_size=8192):
                                            if chunk:
                                                f.write(chunk)
                                else:
                                    print(f"Skipping {link}: \
                                            {content_type} returned")
                            except Exception as e:
                                print(f"Failed to download {link}. Error: {e}")
            try:
                next_button = wait.until(EC.presence_of_element_located((
                    By.XPATH, '//*[@class="next page-numbers"]'))) 
                driver.execute_script("arguments[0].scrollIntoView(true);", 
                                      next_button)
                driver.execute_script("arguments[0].click();", next_button)
                # Wait for page content to load
                wait.until(EC.staleness_of(download_buttons[0]))
                page +=1

            except NoSuchElementException:
                print(f"Scrapped last page, page {page}")
                break
    except Exception as e:
        print(f"An unexpected error occured on page {page}: {e}")
    
    finally:
        driver.quit()

    return filenames, pdf_links