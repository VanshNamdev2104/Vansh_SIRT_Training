import requests
from bs4 import BeautifulSoup

url = "http://quotes.toscrape.com"
einstein_quotes = []

while url:
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    
    # Select each quote block to ensure author and text are correctly paired
    quote_blocks = soup.find_all("div", class_="quote")
    
    for block in quote_blocks:
        author_elem = block.find("small", class_="author")
        quote_elem = block.find("span", class_="text")
        
        if author_elem and quote_elem:
            author_text = author_elem.text.strip()
            if author_text == "Albert Einstein":
                # Strip curly and straight double/single quotes to format uniformly
                quote_text = quote_elem.text.strip("“”\"' ")
                einstein_quotes.append(quote_text)
            
    next_button = soup.find("li", class_="next")
    url = "http://quotes.toscrape.com" + next_button.find("a")["href"] if next_button else None

print("Einstein Quotes:")
print("-----------------")
for i, quote in enumerate(einstein_quotes, 1):
    print(f'{i}. "{quote}"')
