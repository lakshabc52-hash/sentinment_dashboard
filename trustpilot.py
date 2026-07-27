from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


def get_trustpilot_reviews(url):
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    selectors = [
        '[data-service-review-text-typography="true"]',
        '[data-review-content="true"]',
        'p[data-testid="review-content"]',
        'p[class*="typography_body"]',
        'article p'
    ]

    reviews = []

    try:
        driver.get(url)

        # Wait up to 15s for ANY of the selectors to appear
        try:
            WebDriverWait(driver, 15).until(
                lambda d: any(d.find_elements(By.CSS_SELECTOR, sel) for sel in selectors)
            )
        except Exception:
            # Page loaded but no known review structure appeared in time
            return []

        for selector in selectors:
            elements = driver.find_elements(By.CSS_SELECTOR, selector)

            if elements:
                for element in elements:
                    text = element.text.strip()

                    if len(text) > 20 and text not in reviews:
                        reviews.append(text)

                    if len(reviews) >= 50:
                        break
                break  # stop trying other selectors once one worked

        return reviews

    except Exception as e:
        raise RuntimeError(f"Failed to scrape Trustpilot page: {e}")

    finally:
        driver.quit()