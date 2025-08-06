from playwright.sync_api import sync_playwright
import os

def scrape_and_screenshot(url, output_folder='assets/screenshots'):
    os.makedirs(output_folder, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(url)

        title = page.title().replace(" ", "_").replace("/", "_")
        screenshot_path = f"{output_folder}/{title}.png"
        page.screenshot(path=screenshot_path, full_page=True)

        content = page.inner_text("body")
        browser.close()
        return title, content, screenshot_path
