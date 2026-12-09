import requests
import pandas as pd
import matplotlib.pyplot as plt

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 25.03,  # 緯度
    "longitude": 121.56,  # 經度
    "hourly": "temperature_2m",  # 離地 2 公尺高的氣溫
    "forecast_days": 2,  # 未來2天
    "timezone": "Asia/Taipei",
}

response = requests.get(url, params=params, timeout=10)
response.raise_for_status()

data = response.json()
df = pd.DataFrame(data["hourly"])
df["time"] = pd.to_datetime(df["time"])

print(df.head())
print("資料形狀：", df.shape)
print("平均溫度：", df["temperature_2m"].mean())
print("最高溫度：", df["temperature_2m"].max())
print("最低溫度：", df["temperature_2m"].min())

plt.figure(figsize=(10, 5))
plt.plot(df["time"], df["temperature_2m"], marker="o")
plt.xlabel("Time")
plt.ylabel("Temperature (°C)")
plt.title("Hourly Temperature")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# 計算溫度統計值 (平均/最高/最低)
temperature_mean = df["temperature_2m"].mean()
temperature_max = df["temperature_2m"].max()
temperature_min = df["temperature_2m"].min()
# 計算降雨機率統計值 (平均/最高)
rain_probability_mean = df["precipitation_probability"].mean()
rain_probability_max = df["precipitation_probability"].max()
# 格式化輸出統計摘要至終端機
print("=== Weather Summary ===")
print(f"資料筆數：{len(df)}")
print(f"平均溫度：{temperature_mean:.1f} °C")
print(f"最高溫度：{temperature_max:.1f} °C")
print(f"最低溫度：{temperature_min:.1f} °C")
print(f"平均降雨機率：{rain_probability_mean:.1f} %")
print(f"最高降雨機率：{rain_probability_max:.1f} %")
import matplotlib.pyplot as plt

# Create line chart for temperature
plt.figure(figsize=(11, 5))
plt.plot(df["time"], df["temperature_2m"], marker="o", label="Temperature")
plt.xlabel("Time")
plt.ylabel("Temperature (°C)")
plt.title("Hourly Temperature Forecast")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()
# Plotting Hourly Precipitation Probability
plt.figure(figsize=(11, 5))
plt.plot(
    df["time"],
    df["precipitation_probability"],
    marker="o",
    label="Precipitation Probability",
)
plt.xlabel("Time")
plt.ylabel("Probability (%)")
plt.title("Hourly Precipitation Probability")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()
