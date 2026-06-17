import requests
from bs4 import BeautifulSoup


url = 'https://www.technolife.com/category/mobile/mobile-phone'
response = requests.get(url)


soup = BeautifulSoup(response.text, 'html.parser')

title = soup.select('section.relative.w-full h2')
# title2 =soup.select('div.px-4.pt-6 a')

for i in title:
    print(i.get_text())