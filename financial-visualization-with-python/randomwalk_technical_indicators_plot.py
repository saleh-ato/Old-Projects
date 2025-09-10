import numpy as np
import matplotlib.pyplot as plt
import random

def randomwalk1D(n):
    x, y = 0, 0
    timepoints = np.arange(n + 1)
    positions = [y]
    directions = ["UP", "DOWN"]
    for i in range(1, n + 1):
        step = random.choice(directions)
        if step == "UP":
            y += 1
        elif step == "DOWN":
            y -= 1
        positions.append(y)
    return timepoints, np.array(positions)

def EMA(data, period=200):
    ema = np.zeros_like(data, dtype=float)
    alpha = 2 / (period + 1)
    ema[0] = data[0]
    for i in range(1, len(data)):
        ema[i] = alpha * data[i] + (1 - alpha) * ema[i-1]
    return ema

def parabolic_sar(data, af=0.02, max_af=0.2):
    length = len(data)
    psar = np.zeros(length)
    trend = 1  # 1 = uptrend, -1 = downtrend
    ep = data[0]
    psar[0] = data[0]
    acceleration_factor = af

    for i in range(1, length):
        psar[i] = psar[i-1] + acceleration_factor * (ep - psar[i-1])

        if trend == 1:
            if data[i] > ep:
                ep = data[i]
                acceleration_factor = min(acceleration_factor + af, max_af)
            if data[i] < psar[i]:
                trend = -1
                psar[i] = ep
                ep = data[i]
                acceleration_factor = af
        else:
            if data[i] < ep:
                ep = data[i]
                acceleration_factor = min(acceleration_factor + af, max_af)
            if data[i] > psar[i]:
                trend = 1
                psar[i] = ep
                ep = data[i]
                acceleration_factor = af

    return psar

def MACD(data, fast_period=12, slow_period=26, signal_period=9):
    ema_fast = EMA(data, fast_period)
    ema_slow = EMA(data, slow_period)
    macd_line = ema_fast - ema_slow
    signal_line = EMA(macd_line, signal_period)
    histogram = macd_line - signal_line
    return macd_line, signal_line, histogram

# اجرای برنامه اصلی
time_data, pos_data = randomwalk1D(1000)

ema200 = EMA(pos_data, period=200)
psar = parabolic_sar(pos_data)
macd_line, signal_line, hist = MACD(pos_data)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14,9), sharex=True, gridspec_kw={'height_ratios': [3, 1]})

# نمودار اصلی
ax1.plot(time_data, pos_data, label="Position (Price)", color='red')
ax1.plot(time_data, ema200, label="EMA 200", color='blue')
ax1.scatter(time_data, psar, label="Parabolic SAR", color='green', s=10)

bull_signals_x = []
bull_signals_y = []

bear_signals_x = []
bear_signals_y = []

for i in range(1, len(pos_data)):
    macd_cross_up = (macd_line[i-1] < signal_line[i-1]) and (macd_line[i] > signal_line[i])
    macd_cross_down = (macd_line[i-1] > signal_line[i-1]) and (macd_line[i] < signal_line[i])

    # سیگنال گاوی
    if pos_data[i] > ema200[i] and psar[i] < pos_data[i] and macd_cross_up:
        bull_signals_x.append(time_data[i])
        bull_signals_y.append(pos_data[i])

    # سیگنال خرسی
    if pos_data[i] < ema200[i] and psar[i] > pos_data[i] and macd_cross_down:
        bear_signals_x.append(time_data[i])
        bear_signals_y.append(pos_data[i])

ax1.scatter(bull_signals_x, bull_signals_y, color='lime', s=50, label='Bullish Signal', marker='o', edgecolors='black', linewidths=1.5)
ax1.scatter(bear_signals_x, bear_signals_y, color='red', s=50, label='Bearish Signal', marker='o', edgecolors='black', linewidths=1.5)

ax1.set_title("1D Random Walk with EMA 200, Parabolic SAR and MACD")
ax1.legend()
ax1.grid(True)

# نمودار MACD پایین‌تر
ax2.plot(time_data, macd_line, label="MACD Line", color='blue')
ax2.plot(time_data, signal_line, label="Signal Line", color='orange')
ax2.bar(time_data, hist, label="Histogram", color=['green' if h>=0 else 'red' for h in hist], alpha=0.5)

ax2.axhline(0, color='black', linewidth=0.8, linestyle='--')
ax2.set_title("MACD Indicator")
ax2.legend()
ax2.grid(True)

plt.tight_layout()
plt.show()
