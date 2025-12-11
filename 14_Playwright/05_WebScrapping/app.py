
import os 
from pathlib import Path 
from playwright.sync_api import sync_playwright
import time 

os.chdir(Path(__file__).parent) 


def scrape_quotes():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # Set to False to see the browser
        page = browser.new_page()
        page.goto("http://quotes.toscrape.com/")
        
        all_quotes = []
        page_number = 1
        
        while True:
            print(f"Scraping page {page_number}...")
            
            # Wait for quotes to load
            page.wait_for_selector(".quote")
            
            # Extract quotes from the current page
            quote_elements = page.query_selector_all(".quote")
            
            for quote_element in quote_elements:
                text = quote_element.query_selector(".text").inner_text()
                author = quote_element.query_selector(".author").inner_text()
                tags = [tag.inner_text() for tag in quote_element.query_selector_all(".tag")]
                
                all_quotes.append({
                    "text": text, 
                    "author": author,
                    "tags": tags,
                    "page": page_number
                })
            
            # Check if there's a next page
            next_button = page.query_selector("li.next > a")
            
            if next_button:
                # Click the next button
                next_button.click()
                page_number += 1
                
                # Wait for the next page to load
                page.wait_for_selector(".quote")
                time.sleep(1)  # Small delay to avoid overloading the server
            else:
                print("No more pages found.")
                break
        
        print(f"\nFound {len(all_quotes)} quotes from {page_number} pages:")
        for i, quote in enumerate(all_quotes, 1):
            print(f"{i}. '{quote['text']}' - {quote['author']} (Page {quote['page']})")
            print(f"   Tags: {', '.join(quote['tags'])}")
        
        browser.close()
        return all_quotes



if __name__ == "__main__":
    print("Scraping all pages automatically:")
    all_quotes = scrape_quotes()