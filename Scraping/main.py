import requests
from bs4 import BeautifulSoup
import csv

URL = "https://books.toscrape.com/catalogue/page-{}.html"

nb_pages = int(input("Combien de pages voulez-vous scraper ? (max 50) : "))

with open("books.csv", mode="w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    # écrire l'entête
    writer.writerow(["titre", "prix", "stock", "note"])

    for page in range(1, nb_pages + 1):
        print(f"Scraping page {page}")

        response = requests.get(URL.format(page))
        soup = BeautifulSoup(response.content, "html.parser")

        for book in soup.find_all("article", class_="product_pod"):

            titre = book.h3.a["title"]
            prix = book.find("p", class_="price_color").text.strip()
            stock = book.find("p", class_="instock availability").text.strip()
            note = book.p["class"][1]

            prix = prix.replace("Â£", "").replace("£", "")

            # écriture directe dans le CSV
            writer.writerow([titre, prix, stock, note])

print("✅ Scraping terminé")
