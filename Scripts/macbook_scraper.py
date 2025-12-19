# macbook_scraper_full.py
# Scrapes used MacBook listings from OLX India (Kerala/India)
# Author: Your Name / Data Analyst Project

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
import re

def clean_price(text):
    if not text:
        return None
    # remove currency symbol and commas, extract digits
    m = re.search(r'([\d,]+)', text)
    if m:
        return float(m.group(1).replace(',', ''))
    return None

def extract_model(title):
    if not title:
        return None
    title_lower = title.lower()
    if 'macbook pro' in title_lower:
        return 'Pro'
    elif 'macbook air' in title_lower:
        return 'Air'
    else:
        return None

def extract_year(title):
    if not title:
        return None
    m = re.search(r'(20\d{2})', title)
    if m:
        return int(m.group(1))
    return None

def extract_ram(title):
    if not title:
        return None
    m = re.search(r'(\d{2})\s?gb', title.lower())
    if m:
        return int(m.group(1))
    return None

def extract_ssd(title):
    if not title:
        return None
    m = re.search(r'(\d{3,4})\s?gb', title.lower())
    if m:
        return int(m.group(1))
    return None

def main():
    # Setup Chrome options
    options = Options()
    # Uncomment to run headless (no browser window)
    # options.add_argument("--headless")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    wait = WebDriverWait(driver, 15)

    # Base URL - adjust region or search if needed
    base_url = "https://www.olx.in/kerala_g2001160/computers-laptops_c1505/q-macbook?page={}"

    titles, prices, locations, links, models, years, rams, ssds = [], [], [], [], [], [], [], []

    # Number of pages to scrape
    for page in range(1, 6):
        print(f"Scraping page {page} …")
        driver.get(base_url.format(page))
        try:
            # Wait for list items to load (adjust selector if needed)
            wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "li._1DNjI")))
        except Exception as e:
            print(f"⚠️ No listings found or took too long on page {page}. Skipping.")
            continue

        # Scroll down to load dynamic content
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(3)

        items = driver.find_elements(By.CSS_SELECTOR, "li._1DNjI")
        print(f" → Found {len(items)} listings on page {page}")

        for item in items:
            try:
                title = item.find_element(By.CSS_SELECTOR, "._2poNJ").text
            except:
                title = None
            try:
                price_text = item.find_element(By.CSS_SELECTOR, "._2Ks63").text
            except:
                price_text = None
            try:
                location = item.find_element(By.CSS_SELECTOR, "._2VQu4").text
            except:
                location = None
            try:
                link = item.find_element(By.TAG_NAME, "a").get_attribute("href")
            except:
                link = None

            price = clean_price(price_text)
            model = extract_model(title)
            year = extract_year(title)
            ram = extract_ram(title)
            ssd = extract_ssd(title)

            titles.append(title)
            prices.append(price)
            locations.append(location)
            links.append(link)
            models.append(model)
            years.append(year)
            rams.append(ram)
            ssds.append(ssd)

        time.sleep(2)

    driver.quit()

    # Build DataFrame
    df = pd.DataFrame({
        "Title": titles,
        "Model": models,
        "Year": years,
        "RAM_GB": rams,
        "SSD_GB": ssds,
        "Price_Rs": prices,
        "Location": locations,
        "Link": links
    })

    # Drop records without Title or Price
    df = df.dropna(subset=["Title", "Price_Rs"])

    # Save
    df.to_csv("used_macbooks_kerala_full.csv", index=False, encoding="utf-8-sig")
    print(f"\n✅ Scraped {len(df)} listings. Saved as 'used_macbooks_kerala_full.csv'.")

if __name__ == "__main__":
    main()
