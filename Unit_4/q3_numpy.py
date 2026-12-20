# Name: Soumya Sahu
# Roll Number: RU-25-11450
# Unit: 4
# Question Number: 4.3
# Title: NumPy Numerical Weather/Sales Matrix Analyzer
import numpy as np

rng = np.random.default_rng(42)
cities = ["Raipur", "Bhilai", "Bilaspur", "Durg"]

# 1D array of 120 random values -> (30, 4) matrix
flat = rng.uniform(15, 45, size=120).round(1)       # temperatures in deg C
data = flat.reshape(30, 4)
weekly = data[:30].reshape(3, 10, 4)                # (3, 10, 4) view: 3 blocks of 10 days

print("Shape of matrix:", data.shape, "| weekly view:", weekly.shape)
print("First 3 rows:\n", data[:3])

# ---- statistics ----
print("\nRow-wise sum (first 5 days):", data.sum(axis=1)[:5].round(1))
print("Column-wise mean :", {c: float(v) for c, v in zip(cities, data.mean(axis=0).round(2))})
print("Column-wise std  :", {c: float(v) for c, v in zip(cities, data.std(axis=0).round(2))})
print("Hottest day (argmax, day no.):", {c: int(v) + 1 for c, v in zip(cities, data.argmax(axis=0))})

# ---- slicing ----
print("\nBlock 2 (days 11-20), Raipur & Durg:\n", data[10:20][:, [0, 3]][:4], "...")
print("Third block, store index 1 mean:", weekly[2, :, 1].mean().round(2))

# ---- masked median replacement for invalid values ----
# simulate faulty sensor readings (-999) in a few cells, then clean them
data[[3, 11, 20], [0, 2, 1]] = -999.0
invalid = data < 0
print("\nInvalid readings found:", int(invalid.sum()))
masked = np.ma.masked_less(data, 0)
medians = np.ma.median(masked, axis=0).data
clean = np.where(invalid, medians, data)          # broadcasting medians across rows
print("Column medians used:", medians.round(2))
print("Any invalid left?", bool((clean < 0).any()))

# ---- boolean indexing for outliers ----
p90 = np.percentile(clean, 90)
outliers = clean[clean > p90]
print(f"\n90th percentile = {p90:.2f}; outlier count = {outliers.size}")
print("Outlier values:", np.sort(outliers)[::-1])
rows, cols = np.where(clean > p90)
for r, c in list(zip(rows, cols))[:5]:
    print(f"  Day {r + 1}, {cities[c]}: {clean[r, c]}")

# ---- broadcasting ----
fahrenheit = clean * 9 / 5 + 32
share = clean / clean.sum(axis=1, keepdims=True) * 100   # % share per day
print("\nDay 1 in Fahrenheit:", fahrenheit[0].round(1))
print("Day 1 percentage share per city:", share[0].round(2), "sum =", share[0].sum().round(2))
normalised = (clean - clean.mean(axis=0)) / clean.std(axis=0)
print("Normalised column means ~0:", normalised.mean(axis=0).round(6))
