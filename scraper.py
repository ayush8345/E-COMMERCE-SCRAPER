"""
e-commerce-scraper/scraper.py

A simple e-commerce product scraper that fetches and parses product information from a mock website.
This script is for educational purposes and demonstrates basic scraping and data extraction.
"""

import requests
from bs4 import BeautifulSoup
import json
import re

def fetch_page_content(url, headers=None):
    """
    Fetches the HTML content of a given URL.
    Returns the content as a string or None if an error occurs.
    """
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Error fetching {url}: {e}")
        return None

def parse_product_data(html_content):
    """
    Parses product data from the HTML content of a single product page.
    Returns a dictionary of product details.
    """
    if not html_content:
        return None
    
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Extract data using CSS selectors, which are more robust
    product_data = {}
    
    # Example: Extract product name
    name_element = soup.select_one('.product-title')
    product_data['name'] = name_element.get_text(strip=True) if name_element else None
    
    # Example: Extract price. Handles different price formats.
    price_element = soup.select_one('.product-price')
    if price_element:
        price_text = price_element.get_text(strip=True)
        # Use regex to find a number pattern
        match = re.search(r'\d+\.?\d*', price_text)
        product_data['price'] = float(match.group()) if match else None
    else:
        product_data['price'] = None

    # Example: Extract description
    desc_element = soup.select_one('.product-description')
    product_data['description'] = desc_element.get_text(strip=True) if desc_element else None
    
    # Example: Extract all image URLs
    images = [img['src'] for img in soup.select('.product-images img[src]')]
    product_data['images'] = images
    
    return product_data

def scrape_product(url):
    """
    Fetches a product page and extracts the product details.
    """
    print(f"Scraping product from: {url}")
    html = fetch_page_content(url)
    if html:
        data = parse_product_data(html)
        print(f"Scraped data: {json.dumps(data, indent=2)}")
        return data
    return None

if __name__ == "__main__":
    # This is a mock URL for demonstration. In a real project, you would
    # replace this with the URL of the product page you want to scrape.
    MOCK_PRODUCT_URL = "https://example.com/product/12345"
    
    # To test this code, you could save a sample HTML page to a local file
    # and read it instead of fetching it from a live website.
    # For example:
    # with open("mock_product_page.html", "r") as f:
    #     mock_html = f.read()
    #     product_info = parse_product_data(mock_html)
    #     print(json.dumps(product_info, indent=2))
    
    # When running against a live site, be respectful and add delays.
    # For a portfolio project, mocking is a safer and more professional approach.
    pass
