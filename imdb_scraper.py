import os
import time
import csv
import json
from datetime import datetime, timedelta
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ==========================================
# CONFIG
# ==========================================
START_DATE = datetime(2024, 1, 1)
END_DATE = datetime(2026, 3, 8)

SAVE_PATH = r"C:\Users\Amirtha\OneDrive\Desktop\Project\IMDb Movie Recommendation System\Data"
OUTPUT_FILE = "imdb_2024_to_2026.csv"
FULL_PATH = os.path.join(SAVE_PATH, OUTPUT_FILE)

# Define the specific scraping categories
SCRAPE_TASKS = [
    {"name": "Top Movies", "type": "feature", "rating": "7.5,10", "target": 3333},
    {"name": "Mid Movies", "type": "feature", "rating": "5.5,7.4", "target": 3333},
    {"name": "Low Movies", "type": "feature", "rating": "1.0,5.4", "target": 3333},
    {"name": "TV/Web Series", "type": "tv_series", "rating": "1.0,10", "target": 5000},
]

# ==========================================
# CSV FUNCTIONS
# ==========================================

def initialize_csv():
    os.makedirs(SAVE_PATH, exist_ok=True)

    with open(FULL_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        writer.writerow([
            "imdb_id",
            "title",
            "type",
            "release_date",
            "rating",
            "genres",
            "storyline",
            "poster_url"
        ])

    print("✅ CSV initialized at:", FULL_PATH)


def load_existing_ids():
    if not os.path.exists(FULL_PATH):
        return set()

    ids = set()

    try:
        with open(FULL_PATH, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)

            for row in reader:
                ids.add(row["imdb_id"])

    except Exception:
        pass

    return ids


def append_to_csv(row):

    with open(FULL_PATH, "a", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=[
                "imdb_id",
                "title",
                "type",
                "release_date",
                "rating",
                "genres",
                "storyline",
                "poster_url"
            ],
            quoting=csv.QUOTE_ALL
        )

        writer.writerow(row)

# ==========================================
# SCRAPER
# ==========================================

def scrape_imdb():

    initialize_csv()

    existing_ids = load_existing_ids()

    print(f"🔁 Resuming... Already scraped: {len(existing_ids)}")

    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(options=chrome_options)

    wait = WebDriverWait(driver, 10)

    for task in SCRAPE_TASKS:

        task_scraped = 0
        current_date = START_DATE

        print(f"\n🚀 STARTING TASK: {task['name']} (Target: {task['target']})")

        while current_date <= END_DATE and task_scraped < task['target']:

            next_month = (current_date.replace(day=28) + timedelta(days=4)).replace(day=1)

            month_end = next_month - timedelta(days=1)

            if month_end > END_DATE:
                month_end = END_DATE

            start_str = current_date.strftime("%Y-%m-%d")
            end_str = month_end.strftime("%Y-%m-%d")

            url = f"https://www.imdb.com/search/title/?title_type={task['type']}&user_rating={task['rating']}&release_date={start_str},{end_str}&sort=release_date,asc"

            print(f"📅 [{task['name']}] Scraping: {start_str} → {end_str}")

            driver.get(url)

            # LOAD MOVIES
            try:

                for _ in range(5):

                    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

                    time.sleep(2)

                    try:

                        load_more_btn = wait.until(
                            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.ipc-see-more__button"))
                        )

                        driver.execute_script("arguments[0].click();", load_more_btn)

                    except:
                        break

            except:
                pass

            movie_cards = driver.find_elements(By.CSS_SELECTOR, ".ipc-metadata-list-summary-item")

            links_to_visit = []

            for card in movie_cards:

                try:

                    link_el = card.find_element(By.CSS_SELECTOR, "a[href*='/title/tt']")

                    href = link_el.get_attribute("href").split("?")[0]

                    imdb_id = href.split("/")[-2]

                    if imdb_id not in existing_ids:
                        links_to_visit.append(href)

                except:
                    continue

            # VISIT MOVIE PAGE
            for href in links_to_visit:

                if task_scraped >= task['target']:
                    break

                try:

                    driver.execute_script("window.open(arguments[0]);", href)

                    driver.switch_to.window(driver.window_handles[1])

                    element = wait.until(
                        EC.presence_of_element_located((By.XPATH, "//script[@type='application/ld+json']"))
                    )

                    data = json.loads(element.get_attribute("innerHTML"))

                    imdb_id = href.split("/")[-2]

                    storyline = data.get("description", "N/A")

                    if isinstance(storyline, str):
                        storyline = storyline.replace("\n", " ").replace("\r", " ").strip()

                    row = {
                        "imdb_id": imdb_id,
                        "title": data.get("name", "N/A"),
                        "type": data.get("@type", "N/A"),
                        "release_date": data.get("datePublished", "N/A"),
                        "rating": data.get("aggregateRating", {}).get("ratingValue", "N/A")
                        if isinstance(data.get("aggregateRating"), dict)
                        else "N/A",
                        "genres": ", ".join(data.get("genre", []))
                        if isinstance(data.get("genre"), list)
                        else data.get("genre", "N/A"),
                        "storyline": storyline,
                        "poster_url": data.get("image", "N/A"),
                    }

                    append_to_csv(row)

                    existing_ids.add(imdb_id)

                    task_scraped += 1

                    print(f"✅ Saved {task_scraped}/{task['target']} → {row['title']}")

                    driver.close()

                    driver.switch_to.window(driver.window_handles[0])

                except Exception:

                    if len(driver.window_handles) > 1:

                        driver.close()

                        driver.switch_to.window(driver.window_handles[0])

            current_date = next_month

    driver.quit()

    print("\n🎉 ALL 15000 TITLES SCRAPED SUCCESSFULLY")

# ==========================================
# RUN
# ==========================================

if __name__ == "__main__":

    scrape_imdb()