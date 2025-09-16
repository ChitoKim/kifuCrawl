from kifuCrawl import getKifu
from optparse import OptionParser

def main():
  parser = OptionParser()
  
  parser.add_option("-u","--url", type="string", help="Kifu URL")
  parser.add_option("-n","--name", type="string", help="Output File Name", default="0")
  
  opts,_ = parser.parse_args()
  #https://www.badukworld.co.kr/servlets/ProgiboViewerJs?flag=1&key=34669&key1=29th%20Japanese%20Honinbo
  sgf = getKifu(opts.url)
  if opts.name:
    f = open(opts.name, 'w')
    f.write(sgf)
  else:
    print(sgf)


if __name__ == "__main__":
    main()
