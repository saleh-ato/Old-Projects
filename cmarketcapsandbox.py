from requests import Request, Session
from requests.exceptions import ConnectionError, Timeout, TooManyRedirects

# url = 'https://sandbox-api.coinmarketcap.com/v1/cryptocurrency/listings/latest'
# url = 'https://sandbox-api.coinmarketcap.com/v1/cryptocurrency/map'
url = 'https://pro-api.coinmarketcap.com/v1/cryptocurrency/listings/latest'
# parameters = {
#   'start':'1',
#   'limit':'5000',
#   'convert':'USD'
# }
parameters = {
    'start':'1',
    'limit':'50',
    'convert':'USD'
}
headers = {
  'Accepts': 'application/json',
#   'X-CMC_PRO_API_KEY': 'XXXXXXXXXXXX',
}

session = Session()
session.headers.update(headers)

try:
    #response = session.get(url, params=parameters)
    response = session.get(url,params=parameters)
    data = response.json()
    print(data)
except (ConnectionError, Timeout, TooManyRedirects) as e:
    print(e)
f = open("cmc/cmc.txt", "w")
f.write(str(data))
f.close()