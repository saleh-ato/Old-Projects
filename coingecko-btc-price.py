import requests

rq= requests.get('https://api.coingecko.com/api/v3/ping')
# print(rq["gecko_says"]+"\n")
dic1= {
    "ids" :"bitcoin",
    "vs_currencies":"tether"
}
r2=requests.get('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_market_cap=true&include_24hr_vol=true&include_24hr_change=true',data=dic1)
data = r2.json()
print("Price is:\t" + str(data['bitcoin']['usd']))
print("Market Cap:\t" + str(data['bitcoin']['usd_market_cap']))
print("24H Vol:\t" + str(data['bitcoin']['usd_24h_vol']))
print("24H CHG:\t" + str(data['bitcoin']['usd_24h_change'])[0:5] + "%")