# Backtesting Trading Platform Project by Michaela Nolf

# Headers
import csv
from datetime import datetime
import json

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

        # needed to convert to the UNIX time for the lightweight charts
        dt = datetime.strptime(row["datetime"], "%Y-%m-%d %H:%M:%S")
        unix_time = int(dt.timestamp())

        #determine whether bullish or bearish candle
        if open_price > close_price: #if open > close ... bearish
            candleType= "bearish"
        elif open_price < close_price:
            candleType = "bullish"
        else:
            candleType= "neither"

        candle = {  #create candle per row with data
            "time": unix_time,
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

    #now i need the candles into a json to be worked with:
    with open("frontend/candles.json", "w") as f:
        json.dump(candles, f)
