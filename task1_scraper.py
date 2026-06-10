
import requests                       
from bs4 import BeautifulSoup          
import pandas as pd                   

# --- STEP 2: Send a request to the website ---
url = "https://quotes.toscrape.com"
response = requests.get(url)           

print("Status Code:", response.status_code)

soup = BeautifulSoup(response.text, "lxml")

quotes_data = [] 

all_quotes = soup.find_all("div", class_="quote")
# find_all() returns a LIST of all matching tags

print(f"Found {len(all_quotes)} quotes on this page")

# --- STEP 5: Loop through each quote and extract info ---
for quote in all_quotes:
    
    # Extract the quote text (inside <span class="text">)
    text = quote.find("span", class_="text").get_text()
    
    # Extract the author name (inside <small class="author">)
    author = quote.find("small", class_="author").get_text()
    
    # Extract tags (each tag is inside <a class="tag">)
    tags = quote.find_all("a", class_="tag")
    tag_list = [tag.get_text() for tag in tags]  # List comprehension
    tags_str = ", ".join(tag_list)               # Join into one string
    
    # Add to our list as a dictionary
    quotes_data.append({
        "Quote": text,
        "Author": author,
        "Tags": tags_str
    })

# --- STEP 6: Convert to DataFrame and Save ---
df = pd.DataFrame(quotes_data)
print("\n--- Preview of Scraped Data ---")
print(df.head())

# Save to CSV file
df.to_csv("scraped_quotes.csv", index=False)
print("\n✅ Data saved to scraped_quotes.csv")



# ============================================================
# TASK 1 (Advanced): Scrape ALL pages with a loop
# ============================================================

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time   # To add a small delay between requests (polite scraping)

base_url = "https://quotes.toscrape.com/page/{}/"
# {} is a placeholder — we'll fill it with page numbers: 1, 2, 3...

all_quotes = []

for page_number in range(1, 11):   # Pages 1 to 10
    
    url = base_url.format(page_number)  # e.g. /page/1/, /page/2/
    response = requests.get(url)
    
    if response.status_code != 200:
        print(f"Page {page_number} failed. Stopping.")
        break
    
    soup = BeautifulSoup(response.text, "lxml")
    quotes = soup.find_all("div", class_="quote")
    
    for quote in quotes:
        text   = quote.find("span", class_="text").get_text()
        author = quote.find("small", class_="author").get_text()
        tags   = [t.get_text() for t in quote.find_all("a", class_="tag")]
        
        all_quotes.append({
            "Quote": text,
            "Author": author,
            "Tags": ", ".join(tags),
            "Page": page_number
        })
    
    print(f"✅ Page {page_number} scraped — {len(quotes)} quotes found")
    time.sleep(1)   # Wait 1 second between pages (be respectful to servers)

# Save everything
df = pd.DataFrame(all_quotes)
print(f"\nTotal quotes scraped: {len(df)}")
df.to_csv("all_quotes.csv", index=False)
print("✅ Saved to all_quotes.csv")




import os
print(os.getcwd())   # This prints WHERE Python is saving files right now
