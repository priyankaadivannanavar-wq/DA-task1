# ==========================================
# TASK 1 - WEB SCRAPING USING BEAUTIFULSOUP
# ==========================================

# Import required libraries
import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
url = "https://books.toscrape.com/"

# Send request to the website
response = requests.get(url)

# Check if website is accessible
if response.status_code == 200:
    print("Website Connected Successfully!\n")
else:
    print("Failed to Connect!")
    exit()

# Parse HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Find all books
books = soup.find_all("article", class_="product_pod")

# Create empty list
book_data = []

# Loop through every book
for book in books:

    # Book Title
    title = book.h3.a["title"]

    # Book Price
    price = book.find("p", class_="price_color").text

    # Book Rating
    rating = book.p["class"][1]

    # Availability
    availability = book.find("p", class_="instock availability").text.strip()

    # Store data
    book_data.append([title, price, rating, availability])

# Create DataFrame
df = pd.DataFrame(
    book_data,
    columns=["Book Title", "Price", "Rating", "Availability"]
)

# Display Data
print("Books Data:\n")
print(df)

# Save CSV File
df.to_csv("books.csv", index=False)

# Save Excel File
df.to_excel("books.xlsx", index=False)

print("\nData saved successfully!")
print("CSV File  : books.csv")
print("Excel File: books.xlsx")