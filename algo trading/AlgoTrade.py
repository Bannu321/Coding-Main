import datetime as dt
import matplotlib.pyplot as plt
import pandas as pd
import yfinance as yf

plt.style.use("dark_background")


mA_1 = 10
mA_2 = 50

start = dt.datetime.now() - dt.timedelta(days = 365 * 3)
end = dt.datetime.now()

data = pd.DataFrame(yf.download('AAPL',start = start,end =end,group_by="column",auto_adjust=False))
data.columns = data.columns.get_level_values(0)
print(data)

data[f'SMA_{mA_1}'] = data['Adj Close'].rolling(window = mA_1).mean()
data[f'SMA_{mA_2}'] = data['Adj Close'].rolling(window = mA_2).mean()


data = data.iloc[mA_2:]

plt.plot(data['Adj Close'], label="Share Price", color="green")
plt.plot(data[f'SMA_{mA_1}'], label=f"SMA_{mA_1}",color="orange")
plt.plot(data[f'SMA_{mA_2}'], label=f"SMA_{mA_2}",color="purple")
plt.legend(loc="upper left")
# plt.show()

## strategy when avg cross buy or sell

buy_signals = []
sell_signals = []
trigger = 0

for x in range(len(data)):
    if data[f'SMA_{mA_1}'].iloc[x] > data[f'SMA_{mA_2}'].iloc[x] and trigger !=1:
        buy_signals.append(data['Adj Close'].iloc[x])
        sell_signals.append(float('nan'))
        trigger = 1
    elif data[f'SMA_{mA_1}'].iloc[x] < data[f'SMA_{mA_2}'].iloc[x] and trigger !=-1:
        buy_signals.append(float('nan'))
        sell_signals.append(data['Adj Close'].iloc[x])
        trigger = -1
    else:
        buy_signals.append(float('nan'))
        sell_signals.append(float('nan'))

data['BUY_SIG'] = buy_signals
data['SELL_SIG'] = sell_signals


plt.plot(data['Adj Close'], label="Share Price", alpha=0.5)
plt.plot(data[f'SMA_{mA_1}'], label=f"SMA_{mA_1}",color="orange",linestyle="--")
plt.plot(data[f'SMA_{mA_2}'], label=f"SMA_{mA_2}",color="purple",linestyle="--")
plt.scatter(data.index, data['BUY_SIG'], label='Buy signal', marker="^",color="#00ff00", lw = 3)
plt.scatter(data.index, data['SELL_SIG'], label='Sell signal', marker="v",color="#ff0000", lw = 3)
plt.legend(loc="upper left")
plt.show()