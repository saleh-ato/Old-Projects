import requests

url = 'https://rest.coinapi.io/v1/ohlcv/BINANCE_SPOT_BTC_USDT/history?period_id=1HRS&time_start=2022-03-29T00:00:00'
headers = {'X-CoinAPI-Key' : 'XXXXXXXXXXx'}
response = requests.get(url, headers=headers)
dic1 = response.json()
for i in range(len(dic1)):
    try:
        f = open("cmc/test.txt", "a")
        f.write("time_Open:\t"+str(dic1[i]["time_period_start"])+"\n")
        f.write("Open:\t"+str(dic1[i]["price_open"])+"\n")
        f.write("Close:\t"+str(dic1[i]["price_close"])+"\n")
        f.write("High:\t"+str(dic1[i]["price_high"])+"\n")
        f.write("Low:\t"+str(dic1[i]["price_low"])+"\n")
        f.write("Volume:\t"+str(dic1[i]["volume_traded"])+"\n")
        f.write("trades_Count:\t"+str(dic1[i]["trades_count"])+"\n")
        f.close()
    except Exception as e:
        print(e)
# print(dic1)