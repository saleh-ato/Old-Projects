import requests
a=2
rq= requests.get('https://api.coingecko.com/api/v3/ping')
# print(rq["gecko_says"]+"\n")
dic1= {
    "ids" :"bitcoin",
    "vs_currencies":"tether"
}

if a!=2:
    r2=requests.get('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_market_cap=true&include_24hr_vol=true&include_24hr_change=truehttps://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_market_cap=true&include_24hr_vol=true&include_24hr_change=true&include_last_updated_at=true',data=dic1)
    data = r2.json()
    print("Price is:\t" + str(data['bitcoin']['usd']))
    print("Market Cap:\t" + str(data['bitcoin']['usd_market_cap']))
    print("24H Vol:\t" + str(data['bitcoin']['usd_24h_vol']))
    print("24H CHG:\t" + str(data['bitcoin']['usd_24h_change'])[0:5] + "%")

r3=requests.get('https://api.coingecko.com/api/v3/ping')
data = r3.json()
if data['gecko_says']=="(V3) To the Moon!":
    r3=requests.get('https://api.coingecko.com/api/v3/coins/markets')
    data = r3.json()
    print(data)
    