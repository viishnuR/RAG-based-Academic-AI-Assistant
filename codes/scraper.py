import requests
from bs4 import BeautifulSoup
import time
import os
import json
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ==================== CONFIG ====================
BATCH_SIZE = 50          # Number of URLs per batch
DELAY_BETWEEN_URLS = 1   # Seconds between each URL (polite crawling)
DELAY_BETWEEN_BATCHES = 5 # Seconds between batches
MAX_RETRIES = 2          # Retry failed URLs this many times
TIMEOUT = 10             # Request timeout in seconds
PROGRESS_FILE = "scrape_progress.json"  # Tracks completed URLs
OUTPUT_FILE = "scraped_data.txt"        # Stores all scraped text

# ==================== URLS (auto-updated by fetch_sitemap_urls.py) ====================
URLS = [
    "https://www.bdu.ac.in",
    "https://www.bdu.ac.in/administration/",
    "https://www.bdu.ac.in/vice-chancellor/",
    "https://www.bdu.ac.in/hostel/",
    "https://www.bdu.ac.in/facilities/",
    "https://www.bdu.ac.in/departments/",
    "https://www.bdu.ac.in/about-us/"
]

# ==================== HELPERS ====================
def load_progress():
    """Load previously scraped URLs to allow resume."""
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, "r") as f:
            return set(json.load(f))
    return set()

def save_progress(completed):
    """Save progress so scraping can be resumed if interrupted."""
    with open(PROGRESS_FILE, "w") as f:
        json.dump(list(completed), f)

def scrape_url(url, retries=MAX_RETRIES):
    """Scrape a single URL with retry logic."""
    for attempt in range(retries + 1):
        try:
            r = requests.get(
                url,
                timeout=TIMEOUT,
                verify=False,
                headers={"User-Agent": "Mozilla/5.0"}
            )
            if r.status_code != 200:
                print(f"  ⚠️  HTTP {r.status_code}: {url}")
                return None

            soup = BeautifulSoup(r.text, "html.parser")

            # Remove noise
            for tag in soup(["script", "style", "nav", "footer", "header"]):
                tag.decompose()

            text = soup.get_text(separator=" ", strip=True)

            # Skip pages with very little content
            if len(text) < 100:
                print(f"  ⏭️  Skipped (too little content): {url}")
                return None

            return f"[Source: {url}]\n{text}"

        except requests.exceptions.Timeout:
            print(f"  ⏱️  Timeout (attempt {attempt+1}): {url}")
        except Exception as e:
            print(f"  ❌ Error (attempt {attempt+1}): {url} — {e}")

        if attempt < retries:
            time.sleep(2)

    return None

# ==================== MAIN SCRAPE FUNCTION ====================
def scrape_bdu_all(resume=True):
    """
    Scrape all BDU URLs in batches with delays.
    Set resume=True to skip already-scraped URLs.
    """
    completed = load_progress() if resume else set()
    pending = [u for u in URLS if u not in completed]

    total = len(URLS)
    already_done = len(completed)
    print(f"\n{'='*50}")
    print(f"📋 Total URLs   : {total}")
    print(f"✅ Already done : {already_done}")
    print(f"🔄 To scrape    : {len(pending)}")
    print(f"📦 Batch size   : {BATCH_SIZE}")
    print(f"⏱️  Delay/URL    : {DELAY_BETWEEN_URLS}s | Delay/batch: {DELAY_BETWEEN_BATCHES}s")
    print(f"{'='*50}\n")

    all_text = []

    # Load already scraped text if resuming
    if resume and os.path.exists(OUTPUT_FILE):
        with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
            all_text.append(f.read())
        print(f"📂 Loaded existing scraped data from {OUTPUT_FILE}\n")

    # Process in batches
    batches = [pending[i:i+BATCH_SIZE] for i in range(0, len(pending), BATCH_SIZE)]

    for batch_num, batch in enumerate(batches, 1):
        print(f"\n── Batch {batch_num}/{len(batches)} ({len(batch)} URLs) ──")

        for url in batch:
            print(f"  🌐 Scraping: {url}")
            result = scrape_url(url)

            if result:
                all_text.append(result)
                completed.add(url)
                print(f"  ✅ Done")
            else:
                completed.add(url)
                print(f"  ⏭️  Skipped")

            time.sleep(DELAY_BETWEEN_URLS)

        # Save progress after every batch
        save_progress(completed)

        # Save scraped text after every batch
        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            f.write("\n\n".join(all_text))

        scraped_so_far = len(completed)
        print(f"\n💾 Progress saved — {scraped_so_far}/{total} URLs done")

        if batch_num < len(batches):
            print(f"⏳ Waiting {DELAY_BETWEEN_BATCHES}s before next batch...")
            time.sleep(DELAY_BETWEEN_BATCHES)

    print(f"\n{'='*50}")
    print(f"🎉 Scraping complete!")
    print(f"📄 Output saved to: {OUTPUT_FILE}")
    print(f"{'='*50}\n")

    return "\n\n".join(all_text)


def get_bdu_text():
    """
    Returns scraped text. Uses cached file if available,
    otherwise runs a fresh scrape.
    """
    if os.path.exists(OUTPUT_FILE):
        print(f"📂 Loading cached data from {OUTPUT_FILE}")
        with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
            return f.read()
    else:
        print("🔄 No cache found. Starting fresh scrape...")
        return scrape_bdu_all()


# ==================== RUN DIRECTLY ====================
if __name__ == "__main__":
    scrape_bdu_all(resume=True)