import os
import requests
import re
import json
from pypdf import PdfReader

TARIFF_PLAN = "Variabel Online"
CONSUMER_TYPE="Residential"
BASE_URL="https://www.boltenergie.be/nl/prijslijsten"
LANG='nl'



def scrape_pdf_url():
    # Download link to current pdf
    html = requests.get(BASE_URL).text
    pattern = r'<script id="__NEXT_DATA__"[^>]*>([\s\S]*?)<\/script>'
    match = re.search(pattern, html)
    content = match.group(1).strip()
    info = json.loads(content)

    # Download pricelist pdf
    pdf_url = info['props']['pageProps']['products']['electricity']['bolt']
    pdf_url = [d for d in pdf_url if d['name'] == TARIFF_PLAN][0]
    pdf_url = pdf_url['pricelists'][CONSUMER_TYPE][LANG]
    return pdf_url

def download_pdf(pdf_url, pdf_path):
    response = requests.get('https://'+pdf_url)
    with open(pdf_path, "wb") as f:
        f.write(response.content)

def scrape_prices(pdf_path):
    # Scrape prices from pdf
    reader = PdfReader(pdf_path)
    page = reader.pages[0]
    text=page.extract_text()
    text = text.split('\n')
    
    prices = text[5:9]
    prices = [float(p.replace(' ','').replace(',', '.')[2:-4]) for p in prices]
    # prices are in cEUR/kWh, convert to EUR/kWH
    prices = [p/100 for p in prices]
    prices = {
            'elec/single': prices[0],
            'elec/day': prices[1],
            'elec/night': prices[2],
            'elec/night-excl': prices[3],
    }
    return prices

def get_prices():
    pdf_url =   scrape_pdf_url()
    pdf_path = "/tmp/bolt.pdf"
    download_pdf(pdf_url, pdf_path)
    return scrape_prices(pdf_path)




