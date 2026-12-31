# Backtesting Trading Platform Project by Michaela Nolf

# Headers
import csv
from asyncio.windows_events import NULL

# Import 5-minute data
candle_data = "MarketData\MGC_5min_20260120_20260415.csv"

with open(candle_data) as csvfile:
    # Columns = date, opening price, highest price, lowest price, closing price, volume

    #print only the dates listed
    print("Dates catalogued: \n")

    #for row in csv.DictReader(csvfile):

    candles = []
    #need to take the data and strip it into workable pieces
    for row in csv.DictReader(csvfile):
        open_price = float(row["open"])
        close_price = float(row["close"])

        #determine whether bullish or bearish candle
        if open_price > close_price: #if open > close ... bearish
            candleType= "bearish"
        elif open_price < close_price:
            candleType = "bullish"
        else:
            candleType= "neither"

        candle = {  #create candle per row with data
            "time": row["datetime"],
            "open": open_price,
            "high": row["high"],
            "low": row["low"],
            "close": close_price,
            "volume": row["volume"],
            "candleType": candleType
        }
        candles.append(candle)  #add candle to list of candles
        pass

    # print testing completed, and it prints all the data per 5 minute candle in file
    for candle in candles:
        print("Date:", candle["time"])
        print("Open:", candle["open"])
        print("High:", candle["high"])
        print("Low:", candle["low"])
        print("Close:", candle["close"])
        print("Direction:", candle["candleType"])
        pass