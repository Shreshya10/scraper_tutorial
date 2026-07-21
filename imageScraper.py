from bs4 import BeautifulSoup as bs
import requests

def imgscrape():

    # Doing this so we dont have prblm in line 20 later
    url = "https://keithgalli.github.io/web-scraping/"

    response = requests.get(url + "webpage.html")

    if response.status_code == 200:
        # Create Beautifulsoup Object to parse the HTML
        soup = bs(response.content, 'html.parser')

        # Select all the images in the page
        images = (soup.select("div.row div.column img"))


        # Get the URLs of all images
        for _ in range(len(images)):
            image_url = images[_]['src']
            final_url = url + image_url
            img_response = requests.get(final_url)

            if img_response.status_code == 200:
                with open(f"image{_}.jpg", "wb") as imgfile:
                    imgfile.write(img_response.content)
                    print(f"Downloaded image {_}")

            else:
                print(f"Failed to download image {_}")

    else:
        print("Failed to load webpage")
