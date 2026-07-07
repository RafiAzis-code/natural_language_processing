import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import os

urls = [
    "https://nasional.kompas.com/",
    "https://money.kompas.com/",
    "https://edukasi.kompas.com/"
]

headers = {
    "User-Agent": "Mozilla/5.0"
}

data = []

for url in urls:
    print("\nMengambil daftar artikel dari:")
    print(url)

    response = requests.get(url, headers=headers, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    links = []

    for a in soup.find_all("a", href=True):
        href = a["href"]

        if "kompas.com/read/" in href:
            links.append(href)

    links = list(set(links))

    print("Jumlah link artikel ditemukan:", len(links))

    for index, artikel_url in enumerate(links, start=1):
        print(f"Mengambil artikel {index}/{len(links)}")
        print(artikel_url)

        try:
            artikel_response = requests.get(
                artikel_url,
                headers=headers,
                timeout=10
            )

            artikel_soup = BeautifulSoup(
                artikel_response.text,
                "html.parser"
            )

            for p in artikel_soup.find_all("p"):
                teks = p.get_text(strip=True)

                if len(teks) < 80:
                    continue

                if "Baca juga" in teks:
                    continue

                if "Copyright" in teks:
                    continue

                if "Dapatkan lebih banyak" in teks:
                    continue

                if "KOMPAS.com" in teks and len(teks) < 120:
                    continue

                if "Artikel ini telah tayang" in teks:
                    continue

                if "Penulis" in teks:
                    continue

                if "Editor" in teks:
                    continue

                data.append({
                    "text": teks,
                    "label": "formal",
                    "source": artikel_url
                })

            time.sleep(1)

        except Exception as e:
            print("Gagal mengambil artikel:", e)

df = pd.DataFrame(data)

file_path = "scraping_dataset/data_raw/formal/formal.csv"

if os.path.exists(file_path):
    old_df = pd.read_csv(file_path)
    df = pd.concat([old_df, df], ignore_index=True)

df = df.drop_duplicates(subset=["text"])

print("\nJumlah data formal terkumpul:")
print(len(df))

print("\nJumlah data unik:")
print(df["text"].nunique())

print("\nPreview:")
print(df.head(10))

df.to_csv(
    file_path,
    index=False
)

print("\nBerhasil disimpan ke data_raw/formal/formal.csv")