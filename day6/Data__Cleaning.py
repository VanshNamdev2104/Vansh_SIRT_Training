import pandas as pd
import requests
from bs4 import BeautifulSoup
# df = pd.read_csv("day6/Book1.csv")
# print(df.head())
# print(df.info())
# print(df.describe())

url = "https://www.playstation.com/en-in/"

response = requests.get(url)

# print(response.status_code)
# print(response.text)

soup = BeautifulSoup(response.text,"html.parser")
title = soup.title.text
print(f"title: {title}")

h1 = soup.find("h1")
print(h1.text)

p = soup.find("p")
print(p.text)
a = soup.find_all("a")
for link in a:
    print(link.text)
    print(link.get("href"))


