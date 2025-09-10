import pandas as pd
import mplfinance as mpf
urlfile="./changed.csv"
daily = pd.read_csv(urlfile,index_col=0,parse_dates=True)
daily.index.name = 'Date'
daily.shape
daily.head(3)
daily.tail(3)

mpf.plot(daily)
