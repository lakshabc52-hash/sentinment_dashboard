from scrapers.trustpilot import get_trustpilot_reviews


def get_reviews(product_url):
    product_url = product_url.strip()

    if "trustpilot.com" in product_url.lower():
        return get_trustpilot_reviews(product_url)

    raise ValueError("Unsupported site. Currently only Trustpilot URLs are supported.")