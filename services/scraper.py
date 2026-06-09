from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import os


SCREENSHOT_DIR = "screenshots"


def ensure_dirs():
    """
    Create required folders if they don't exist.
    """
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)


def scrape_website(url: str):
    """
    Visits a website and returns:
    - screenshot path
    - cleaned text content
    - page title
    - raw html
    """

    ensure_dirs()

    screenshot_path = os.path.join(
        SCREENSHOT_DIR,
        "website.png"
    )

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=True
        )

        page = browser.new_page(
            viewport={
                "width": 1440,
                "height": 3000
            }
        )

        page.goto(
            url,
            wait_until="networkidle",
            timeout=60000
        )

        page.screenshot(
            path=screenshot_path,
            full_page=True
        )

        html = page.content()

        title = page.title()

        browser.close()

    soup = BeautifulSoup(
        html,
        "lxml"
    )

    # remove noisy tags
    for tag in soup(
        [
            "script",
            "style",
            "noscript",
            "svg"
        ]
    ):
        tag.decompose()

    text_content = soup.get_text(
        separator="\n",
        strip=True
    )

    # limit text sent to LLM
    text_content = text_content[:15000]

    return {
        "title": title,
        "html": html,
        "text": text_content,
        "screenshot": screenshot_path
    }


if __name__ == "__main__":

    test_url = "https://stripe.com"

    result = scrape_website(test_url)

    print("TITLE:")
    print(result["title"])

    print("\nTEXT SAMPLE:")
    print(result["text"][:500])

    print("\nSCREENSHOT:")
    print(result["screenshot"])