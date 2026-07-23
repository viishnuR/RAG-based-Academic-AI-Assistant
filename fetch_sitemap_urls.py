"""
Run this script locally to:
1. Fetch all URLs from https://bdu.ac.in/sitemap.xml
2. Filter out junk/irrelevant URLs
3. Automatically update scraper.py and data_collector.py with clean URLs

Usage:
    python3 fetch_sitemap_urls.py
"""

import requests
from bs4 import BeautifulSoup
import re
import os
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

SITEMAP_URL = "https://bdu.ac.in/sitemap.xml"

# ==================== FILTER RULES ====================
# URLs containing these strings will be excluded
EXCLUDE_KEYWORDS = [
    "404",
    "footer",
    "header",
    "navbar",
    "var.php",
    "index.php",
    "COVID-MOOC",
    "MOOC",
    "DEBIT-AIR",
    "IPR-COVID",
    "National-Institutional-Ranking-Framework",
    "wp-content",
    "wp-includes",
    "wp-json",
    "feed",
    "xmlrpc",
    "tag/",
    "page/",
    "comment",
    "trackback",
    "attachment",
    "?replytocom",
    "?p=",
    "#",
    "convocation",
    "a-z.php",
]

# Only keep URLs from this domain
ALLOWED_DOMAIN = "bdu.ac.in"

# Only keep URLs with these extensions (or no extension = clean URLs)
ALLOWED_EXTENSIONS = [".php", ".html", ".htm", ""]  # "" = no extension (clean URLs)

def is_useful_url(url):
    """Return True if URL is worth scraping."""
    # Must be from BDU domain
    if ALLOWED_DOMAIN not in url:
        return False

    # Exclude junk keywords
    for kw in EXCLUDE_KEYWORDS:
        if kw.lower() in url.lower():
            return False

    # Check extension
    path = url.split("?")[0].rstrip("/")
    ext = os.path.splitext(path)[1].lower()
    if ext and ext not in ALLOWED_EXTENSIONS:
        return False

    return True


def fetch_sitemap_urls(sitemap_url):
    """Fetch and parse all URLs from a sitemap (including nested sitemaps)."""
    all_urls = []

    try:
        r = requests.get(sitemap_url, verify=False, timeout=15,
                         headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(r.content, "xml")

        # Check if this is a sitemap index (contains other sitemaps)
        sitemaps = soup.find_all("sitemap")
        if sitemaps:
            print(f"Found sitemap index with {len(sitemaps)} sub-sitemaps")
            for sitemap in sitemaps:
                loc = sitemap.find("loc")
                if loc:
                    sub_url = loc.text.strip()
                    print(f"  Fetching sub-sitemap: {sub_url}")
                    all_urls.extend(fetch_sitemap_urls(sub_url))
        else:
            # Regular sitemap with <url> entries
            urls = soup.find_all("url")
            for url in urls:
                loc = url.find("loc")
                if loc:
                    all_urls.append(loc.text.strip())
            print(f"  Found {len(urls)} URLs in {sitemap_url}")

    except Exception as e:
        print(f"❌ Failed to fetch {sitemap_url}: {e}")

    return all_urls


def update_file(filepath, url_list, var_name):
    """Replace the URL list variable in a Python file."""
    if not os.path.exists(filepath):
        print(f"⚠️  File not found: {filepath}")
        return

    formatted_urls = '[\n'
    for url in url_list:
        formatted_urls += f'    "{url}",\n'
    formatted_urls += ']'

    with open(filepath, "r") as f:
        content = f.read()

    # Replace the existing URL list using regex
    pattern = rf'{var_name}\s*=\s*\[.*?\]'
    new_content = re.sub(pattern, f'{var_name} = {formatted_urls}', content, flags=re.DOTALL)

    with open(filepath, "w") as f:
        f.write(new_content)

    print(f"✅ Updated {filepath} with {len(url_list)} URLs")


if __name__ == "__main__":
    print(f"Fetching sitemap from: {SITEMAP_URL}\n")
    all_urls = fetch_sitemap_urls(SITEMAP_URL)

    if not all_urls:
        print("No URLs found. Exiting.")
        exit(1)

    print(f"\n📦 Total URLs before filtering: {len(all_urls)}")

    # Filter URLs
    clean_urls = [u for u in all_urls if is_useful_url(u)]
    # Remove duplicates while preserving order
    seen = set()
    unique_urls = []
    for u in clean_urls:
        if u not in seen:
            seen.add(u)
            unique_urls.append(u)

    removed = len(all_urls) - len(unique_urls)
    print(f"🧹 Removed {removed} junk/duplicate URLs")
    print(f"✅ Clean URLs remaining: {len(unique_urls)}")

    # Print a preview
    print("\nPreview (first 10 clean URLs):")
    for u in unique_urls[:10]:
        print(f"  {u}")

    # Update both files
    print("\nUpdating files...")
    update_file("scraper.py", unique_urls, "URLS")
    update_file("data_collector.py", unique_urls, "BDU_URLS")

    # Save clean URLs to text file
    with open("sitemap_urls.txt", "w") as f:
        f.write(f"Total clean URLs: {len(unique_urls)}\n\n")
        for u in unique_urls:
            f.write(u + "\n")

    print(f"\n📄 All clean URLs saved to sitemap_urls.txt")