import streamlit as st
import requests
from bs4 import BeautifulSoup


url = 'https://www.technolife.com/category/mobile/mobile-phone'

response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

dis = soup.select('section.relative.w-full h2')
prices = soup.select('section.relative.w-full p.text-primary-shade-1')
images = soup.select('section.relative.w-full img')

img_src = []
i = 0
for item in images:
    img_url = 'https://www.technolife.com/' + item.get('src')
    
    with open(f'./session6/web_scraping/src/images/img_{i}.png', 'wb') as file:
        r = requests.get(img_url).content
        file.write(r)
    img_src.append(f'./session6/web_scraping/src/images/img_{i}.png')
    i += 1


st.title("Techno Life")
st.caption("سایت فروش موبایل")
st.divider()

for i in range(min(len(dis), len(prices), len(img_src))):
    col1, col2 = st.columns([1, 2])

    with col1:
        st.image(img_src[i], width=150)
    
    with col2:
        st.subheader(dis[i].get_text())
        st.write(f"  قیمت: {prices[i].get_text()}  ")
    
    st.divider()