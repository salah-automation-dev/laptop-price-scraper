import requests
from bs4 import BeautifulSoup
import pandas as pd
headers ={"User-Agent":"Mozilla/5.0"}
data = []
for page in range(1,4):
    url = f"https://webscraper.io/test-sites/e-commerce/static/computers/laptops?page={page}"
    try:
        resp = requests.get(url,headers=headers,timeout=5)
        resp.encoding = "utf-8"
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text,"html.parser")
        caption= soup.find_all("div", class_="caption")
        for laptop in caption:
            title = laptop.find("a" , class_="title")["title"]
            price = laptop.find("span", {"itemprop":"price"}).get_text(strip=True)
            price_number = float(price.replace("$","").replace(",",""))

            data.append({"title":title,"price":price_number})
    except requests.exceptions.RequestException as e:
        print(f"الصفحه التي فيها مشكله{page}:{e}")
        continue
df = pd.DataFrame(data)
df.to_csv("laptops.csv", index=False, encoding="utf_8_sig")
print(f"اغلي لابتوب {df['price'].max()}")
print(f"ارخص لابتوب {df['price'].min()}")
print(f"تم بنجاح {len(df)}")


