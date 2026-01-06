import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('flight_log.csv')

# preview
print(df.head())

# 1. Flight Path (Latitude vs Longitude)
plt.figure(figsize=(8, 8))
plt.plot(df['Lon'], df['Lat'], marker='x', linestyle='-', color='blue')

# Start and End Points
plt.plot(df['Lon'].iloc[0], df['Lat'].iloc[0], 'go', label='Start', markersize=10)

plt.plot(df['Lon'].iloc[-1], df['Lat'].iloc[-1], 'rx', label='End', markersize=10)

plt.title('Flight Path')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.legend()
plt.axis('equal')

# 2. Altitude vs Time
plt.figure(figsize=(10, 4))

start_time = df['Timestamp'].iloc[0]
relative_time = df['Timestamp'] - start_time

plt .plot(relative_time, df['Alt'], color='orange')
plt.title('Altitude vs Time')
plt.xlabel('Time (s)')
plt.ylabel('Altitude (m)')
plt.grid(True)

plt.show()