import pandas as pd
import matplotlib.pyplot as plt


# 1. تحميل ومعاينة البيانات
url = "https://rcs.bu.edu/examples/python/DataAnalysis/flights.csv"
df = pd.read_csv(url)

print(df.head(10))
print(df.shape)
df.info()

# 2. تنظيف البيانات
df['dep_delay'] = df['dep_delay'].fillna(0)
df['arr_delay'] = df['arr_delay'].fillna(0)
df.dropna(subset=['air_time'], inplace=True)

# 3. الإحصاء الوصفي
print(df[['dep_delay', 'arr_delay']].describe())
print("Max distance:", df['distance'].max())
print("Min distance:", df['distance'].min())

# 4. التجميع
carrier_avg = df.groupby('carrier')[['dep_delay', 'arr_delay']].mean()
print(carrier_avg)

origin_stats = df.groupby('origin').agg({'flight': 'count', 'distance': 'sum'})
print(origin_stats)

# ─────────────────────────────────────────────
# 5. Visualization
# ─────────────────────────────────────────────
# Chart 1: Bar Chart - Average Arrival Delay per Carrier

# Bar chart showing the average arrival delay per carrier

plt.figure(figsize=(10, 6))
carrier_avg['arr_delay'].plot(kind='bar', color='skyblue')
plt.title('Average Arrival Delay per Carrier')
plt.xlabel('Carrier')
plt.ylabel('Average Delay (minutes)')
plt.show()

# Chart 2: Line Chart - Total Flights per Month

# Line chart of the total number of flights per month


plt.figure(figsize=(10, 6))
df.groupby('month').size().plot(kind='line', marker='o', color='green')
plt.title('Total Number of Flights per Month')
plt.xlabel('Month')
plt.ylabel('Number of Flights')
plt.grid(True)
plt.show()

# Chart 3: Histogram - Distribution of Departure Delays

# Histogram of departure delays (dep_delay)

plt.figure(figsize=(10, 6))
plt.hist(df['dep_delay'], bins=50, range=[-20, 150],
         color='orange', edgecolor='black')
plt.title('Distribution of Departure Delays')
plt.xlabel('Delay (minutes)')
plt.ylabel('Frequency')
plt.show()

# Scatter plot of distance vs. arrival delay

plt.figure(figsize=(10, 6))
plt.scatter(df['distance'], df['arr_delay'],
            alpha=0.3, color='purple')
plt.title('Distance vs. Arrival Delay')
plt.xlabel('Distance (miles)')
plt.ylabel('Arrival Delay (minutes)')
plt.show()