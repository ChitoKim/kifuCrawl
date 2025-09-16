import requests
from bs4 import BeautifulSoup

def main():
  headers = {'User-Agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)AppleWebKit/537.36 (KHTML, like Gecko) Chrome/73.0.3683.86 Safari/537.36'}
  data = requests.get('https://www.badukworld.co.kr/servlets/ProgiboViewerJs?flag=1&key=34669&key1=29th%20Japanese%20Honinbo', headers=headers)
  soup = BeautifulSoup(data.text, 'html.parser')

  #print(soup)
  sgf = soup.find('div', id='gibo').text
  print(sgf)


if __name__ == "__main__":
    main()
