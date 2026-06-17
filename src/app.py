import requests
from bs4 import BeautifulSoup

url ='https://www.python.org/'
response = requests.get(url)

soup = BeautifulSoup(response.text, 'html.parser')

# # print(soup)

# latest_news_item =soup.find_all('div', attrs={'class': 'medium-widget blog-widget'})
# print('len', len(latest_news_item))
# print(latest_news_item)


# titles = latest_news_item[0].find_all('a')
# time = latest_news_item[0].find_all('time')
# print(titles)
# for title in titles:
#     for t in time:
#         print(title.get_text())
#         print(title.get('href'))
#         print(t.get('datetime'))
#         print('_'*30)


event_section = soup.select('div.medium-widget.event-widget.last a')
event_time = soup.select('div.medium-widget.event-widget.last  ul.menu time')
for item in event_section:
     print(item.get_text())

for i in event_time:
     print(i.get('datetime'))


# for i in range(len(event_section)):
#      print(event_section[i].get_text())
#      print(event_time[i].get_text())
