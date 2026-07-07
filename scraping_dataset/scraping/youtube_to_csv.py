from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
import re
import os

video_urls = [
    "https://youtu.be/2FPx1_CUzYQ?si=Fe6ih1yS0aYA0akO",
    "https://youtu.be/SizWuVou-BI?si=BANrxjVYabhSqxag",
    "https://youtu.be/veWY9CD5j1Q?si=E3OG87KhumTa7AbI",
    "https://youtu.be/BHGubCLK9CE?si=cwA20ycfxxF9pkKK",
    "https://youtu.be/BKvT1G3jt6Y?si=YauSLIloEARPGoIP",
    "https://youtu.be/zr0EVcy5Hk0?si=z6lU08l_WSHULXxA",
    "https://youtu.be/8AL9uJwbbWQ?si=Mqcm5FRFF_PbxrB8"
]

spam_keywords = [
    "instagram", "discord", "join", "follow", "roblox",
    "top up", "http", "www.", "subscribe", "channel",
    "wa.me", "t.me", "promo", "slot", "judi"
]

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

data = []

for video_url in video_urls:
    print("\nMengambil komentar dari:")
    print(video_url)

    driver.get(video_url)
    time.sleep(6)

    for i in range(15):
        driver.execute_script("window.scrollBy(0, 900);")
        time.sleep(2)

    comments = driver.find_elements(By.CSS_SELECTOR, "#content-text")

    print("Jumlah komentar ditemukan:", len(comments))

    for comment in comments:
        text = comment.text.strip()

        text = re.sub(r'^\d+:\d+\s*', '', text)
        text = re.sub(r'\s+', ' ', text).strip()

        if len(text) < 25:
            continue

        if len(text) > 300:
            continue

        if any(keyword in text.lower() for keyword in spam_keywords):
            continue

        data.append({
            "text": text,
            "label": "nonformal",
            "source": video_url
        })

driver.quit()

df = pd.DataFrame(data)

file_path = "scraping_dataset/data_raw/nonformal/nonformal.csv"

if os.path.exists(file_path):
    old_df = pd.read_csv(file_path)
    df = pd.concat([old_df, df], ignore_index=True)

df = df.drop_duplicates(subset=["text"])

print("\nJumlah data nonformal terkumpul:")
print(len(df))

print("\nPreview:")
print(df.head(10))

df.to_csv(
    file_path,
    index=False
)

print("\nBerhasil disimpan ke data_raw/nonformal/nonformal.csv")