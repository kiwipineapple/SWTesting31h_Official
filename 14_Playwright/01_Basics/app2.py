import os 
from pathlib import Path 
from playwright.sync_api import sync_playwright


os.chdir(Path(__file__).parent) 


with sync_playwright() as p:
    # Open the browser
    browser = p.firefox.launch(headless=False)
    
    # Create a browser context with video recording enabled
    context = browser.new_context(
        record_video_dir="./assets/videos/",  # Directory to save videos
        record_video_size={"width": 1280, "height": 720}  # Optional: set video size
    )
    
    # Create a new page from the context
    page = context.new_page()

    # Open the website
    page.goto("https://en.wikipedia.org/wiki/List_of_HTTP_status_codes")

    # Get the page title
    print(f"Page title: {page.title()}")

    # Take a screenshot
    page.screenshot(path="./assets/01_example.png")
    
    # IMPORTANT: Close the context to finalize the video recording
    context.close()
    
    # Close the browser
    browser.close()