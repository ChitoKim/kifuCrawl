from kifuCrawl import getKifu

def main():
  sgf = getKifu('https://www.badukworld.co.kr/servlets/ProgiboViewerJs?flag=1&key=34669&key1=29th%20Japanese%20Honinbo')
  print(sgf)


if __name__ == "__main__":
    main()
