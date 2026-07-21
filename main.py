from bs4 import BeautifulSoup as bs
import requests
import re
from imageScraper import imgscrape
from tableScraper import table_scrape
import sys

def word_scrape(word): # Scrapes all sentences with the inputted word in them from fun-facts section

    # Load webpage content
    response = requests.get("https://keithgalli.github.io/web-scraping/webpage.html")

    #Convert to BeautifulSoup object
    soup = bs(response.content, "html.parser")
    print(type(soup))

    #Find all the facts in the page with the inputted word in it

    # Both facts and facts_with_is are list type objects
    facts = soup.select("ul.fun-facts li")
    facts_with_word = [fact.find(string = re.compile(word)) for fact in facts if fact.find(string=re.compile(word)) is not None]

    print(*facts_with_word)

def main():
    selection = input("""
        What do you want to scrape
        Select 1. To scrape the table from the webpage
        Select 2. To scrape all sentences with a word in them from fun-facts section
        Select 3. To scrape the nature images from the webpage
        Select 4. To Exit the Program
        """)
    match selection:
        case "1":
            table_scrape()
        case "2":
            word_scrape(input("Enter a word to search for: "))
        case "3":
            imgscrape()
        case "4":
            sys.exit()

if __name__ == "__main__":
    main()
