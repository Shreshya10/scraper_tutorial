from bs4 import BeautifulSoup as bs
import requests
import pandas as pd

def table_scrape():

    # Load webpage content
    response = requests.get("https://keithgalli.github.io/web-scraping/webpage.html")

    #Convert to BeautifulSoup object
    soup = bs(response.content, "html.parser")

    table = soup.select("table.hockey-stats")[0]

    col = table.find("thead").find_all("th")
    col_headers: list = []
    for th in col:
        col_headers.append(th.text)

    rows = table.find("tbody").find_all("tr")

    # Enpty list to store all the rows
    l: list = []

    for tr in rows:
        td = tr.find_all("td")

        row_data = [cell.text.strip() for cell in td] # 1. Creates a list
        l.append(row_data)                            # 2. Appends that list

    dataFrame = pd.DataFrame(l, columns = col_headers)
    print(dataFrame.head())
