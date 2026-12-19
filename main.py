import requests
import pandas as pd
import time
import matplotlib.pyplot as plt
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://books.toscrape.com/"

titles = []
prices = []
availability_list = []
ratings = []
product_urls = []
categories = []

page_number = 1

while True:

    if page_number == 1:
        page_url = url
    else:
        page_url = f"https://books.toscrape.com/catalogue/page-{page_number}.html"

    response = requests.get(page_url, timeout=20)

    if response.status_code != 200:
        break

    soup = BeautifulSoup(response.content, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    print(f"Page {page_number}: {len(books)} books found")

    for book in books:

        title = book.find("h3").find("a")["title"]

        price = book.find("p", class_="price_color").text
        price = price.replace("Â£", "").replace("£", "").strip()
        price = float(price)

        
        availability = book.find(
            "p", class_="instock availability"
        ).text.strip()

        rating = book.find("p", class_="star-rating")["class"][1]

        book_link = book.find("h3").find("a")["href"]
        product_url = urljoin(page_url, book_link)

        product_response = requests.get(product_url, timeout=20)
        product_soup = BeautifulSoup(
            product_response.content, "html.parser"
        )

        breadcrumb = product_soup.find("ul", class_="breadcrumb")

        category = breadcrumb.find_all("li")[-2].get_text(strip=True)

        titles.append(title)
        prices.append(price)
        availability_list.append(availability)
        ratings.append(rating)
        product_urls.append(product_url)
        categories.append(category)

        time.sleep(0.2)

    page_number += 1



print("\nTotal Books:", len(titles))
print("Total Product URLs:", len(product_urls))
print("Total Categories:", len(categories))

data = {
    "Book_Title": titles,
    "Price": prices,
    "Availability": availability_list,
    "Rating": ratings,
    "Product_URL": product_urls,
    "Category": categories
}

df = pd.DataFrame(data)

print("\nScraped Dataset:")
print(df)

print("\nDataset Shape:", df.shape)

print("\nDataset Information:")
df.info()

print("\nFirst 5 Records:")
print(df.head())

print("\nBooks by Category:")
print(df["Category"].value_counts())


df.to_csv("books_all_pages_with_categories.csv", index=False)

print("\nDataset exported successfully!")


print("\n--- DATA ANALYSIS ---")

print("\n1. Average Book Price:")
print(df["Price"].mean())

print("\n2. Most Expensive Book:")
print(df.loc[df["Price"].idxmax()])

print("\n3. Cheapest Book:")
print(df.loc[df["Price"].idxmin()])

print("\n4. Total Books by Category:")
print(df["Category"].value_counts().head(10))

print("\n5. Average Price by Category:")
print(df.groupby("Category")["Price"].mean().sort_values(ascending=False))



print("\n--- DATA VALIDATION ---")

print("\n1. Missing Values:")
print(df.isnull().sum())

print("\n2. Duplicate Records:")
print(df.duplicated().sum())

print("\n3. Duplicate Book Titles:")
print(df["Book_Title"].duplicated().sum())

print("\n4. Price Validation:")
print("Minimum Price:", df["Price"].min())
print("Maximum Price:", df["Price"].max())
print("Negative Prices:", (df["Price"] < 0).sum())

print("\n5. Rating Distribution:")
print(df["Rating"].value_counts())

print("\n6. Availability Distribution:")
print(df["Availability"].value_counts())

print("\n7. Total Unique Categories:")
print(df["Category"].nunique())


duplicate_books = df[df["Book_Title"].duplicated(keep=False)]

print("\nDuplicate Book Details:")
print(duplicate_books[["Book_Title", "Category", "Price"]])



category_counts = df["Category"].value_counts().head(10)

plt.figure(figsize=(12, 6))

category_counts.plot(kind="bar", edgecolor="black")

plt.title("Top 10 Book Categories", fontsize=16)
plt.xlabel("Book Categories")
plt.ylabel("Number of Books")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig("top_10_book_categories.png")
plt.show()



plt.figure(figsize=(10, 6))

plt.hist(df["Price"], bins=15, edgecolor="black")

plt.title("Distribution of Book Prices", fontsize=16)
plt.xlabel("Book Price (£)")
plt.ylabel("Number of Books")

plt.tight_layout()
plt.savefig("book_price_distribution.png")
plt.show()



rating_counts = df["Rating"].value_counts()

rating_order = ["One", "Two", "Three", "Four", "Five"]
rating_counts = rating_counts.reindex(rating_order)

plt.figure(figsize=(10, 6))

rating_counts.plot(kind="bar", edgecolor="black")

plt.title("Book Rating Distribution", fontsize=16)
plt.xlabel("Star Rating")
plt.ylabel("Number of Books")

plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("book_rating_distribution.png")
plt.show()


average_prices = df.groupby("Category")["Price"].mean()

top_10_average_prices = average_prices.sort_values(
    ascending=False
).head(10).sort_values()

plt.figure(figsize=(12, 7))

top_10_average_prices.plot(
    kind="barh",
    edgecolor="black"
)

plt.title("Top 10 Categories by Average Book Price", fontsize=16)
plt.xlabel("Average Book Price (£)")
plt.ylabel("Book Category")

plt.tight_layout()

plt.savefig("average_price_by_category.png")
print("Chart 4 saved successfully!")
print("File location:", __import__("os").path.abspath("average_price_by_category.png"))
plt.show()
