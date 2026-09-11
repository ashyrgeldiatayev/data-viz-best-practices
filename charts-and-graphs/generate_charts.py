import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("images", exist_ok=True)

rng = np.random.default_rng(42)

# --- Box Plot ---
data = [rng.normal(loc, 10, 100) for loc in [50, 60, 45, 70]]
fig, ax = plt.subplots()
ax.boxplot(data, labels=["Team A", "Team B", "Team C", "Team D"])
ax.set_title("Box Plot — Exam Score Distribution by Team")
ax.set_ylabel("Score")
fig.savefig("images/box_plot.png", bbox_inches="tight")
plt.close()

# --- Scatter Plot ---
height = rng.normal(170, 10, 100)
weight = height * 0.4 + rng.normal(0, 5, 100)
fig, ax = plt.subplots()
ax.scatter(height, weight, alpha=0.6)
m, b = np.polyfit(height, weight, 1)
ax.plot(height, m * height + b, color="red", label="Trend line")
ax.set_title("Scatter Plot — Height vs. Weight")
ax.set_xlabel("Height (cm)")
ax.set_ylabel("Weight (kg)")
ax.legend()
fig.savefig("images/scatter_plot.png", bbox_inches="tight")
plt.close()

# --- Bubble Chart ---
x = rng.uniform(1, 10, 15)
y = rng.uniform(1, 10, 15)
size = rng.uniform(100, 1000, 15)
fig, ax = plt.subplots()
ax.scatter(x, y, s=size, alpha=0.5, color="steelblue")
ax.set_title("Bubble Chart — GDP vs. Life Expectancy (bubble = population)")
ax.set_xlabel("GDP (arbitrary)")
ax.set_ylabel("Life Expectancy")
fig.savefig("images/bubble_chart.png", bbox_inches="tight")
plt.close()

# --- Line Graph ---
months = pd.date_range("2024-01", periods=12, freq="MS")
traffic = rng.integers(1000, 5000, 12).cumsum()
fig, ax = plt.subplots()
ax.plot(months, traffic, marker="o")
ax.set_title("Line Graph — Monthly Website Traffic")
ax.set_xlabel("Month")
ax.set_ylabel("Visitors")
fig.autofmt_xdate()
fig.savefig("images/line_graph.png", bbox_inches="tight")
plt.close()

# --- Bar Chart ---
categories = ["Electronics", "Clothing", "Food", "Books", "Toys"]
sales = [4200, 3100, 5400, 1800, 2600]
fig, ax = plt.subplots()
bars = ax.bar(categories, sales, color="steelblue")
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() / 2,
            f"{int(bar.get_height()):,}", ha="center", va="center", color="white", fontsize=9)
ax.set_title("Bar Chart — Sales by Category")
ax.set_ylabel("Sales ($)")
fig.savefig("images/bar_chart.png", bbox_inches="tight")
plt.close()

# --- Histogram ---
heights = rng.normal(170, 10, 500)
fig, ax = plt.subplots()
ax.hist(heights, bins=20, color="steelblue", edgecolor="white")
ax.set_title("Histogram — Height Distribution")
ax.set_xlabel("Height (cm)")
ax.set_ylabel("Count")
fig.savefig("images/histogram.png", bbox_inches="tight")
plt.close()

# --- Pie Chart ---
labels = ["Chrome", "Safari", "Firefox", "Edge", "Other"]
sizes = [65, 19, 4, 4, 8]
fig, ax = plt.subplots()
ax.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=90)
ax.set_title("Pie Chart — Browser Market Share")
fig.savefig("images/pie_chart.png", bbox_inches="tight")
plt.close()

# --- Stacked Bar Chart ---
regions = ["North", "South", "East", "West"]
product_a = [300, 200, 400, 150]
product_b = [200, 300, 100, 250]
product_c = [100, 150, 200, 200]
x = np.arange(len(regions))
fig, ax = plt.subplots()
ax.bar(x, product_a, label="Product A")
ax.bar(x, product_b, bottom=product_a, label="Product B")
ax.bar(x, product_c, bottom=np.array(product_a) + np.array(product_b), label="Product C")
ax.set_xticks(x)
ax.set_xticklabels(regions)
ax.set_title("Stacked Bar Chart — Sales by Region and Product")
ax.set_ylabel("Sales")
ax.legend()
fig.savefig("images/stacked_bar_chart.png", bbox_inches="tight")
plt.close()

# --- Grouped Bar Chart ---
quarters = ["Q1", "Q2", "Q3", "Q4"]
line_a = [120, 150, 130, 170]
line_b = [90, 110, 140, 160]
x = np.arange(len(quarters))
width = 0.35
fig, ax = plt.subplots()
ax.bar(x - width / 2, line_a, width, label="Product Line A")
ax.bar(x + width / 2, line_b, width, label="Product Line B")
ax.set_xticks(x)
ax.set_xticklabels(quarters)
ax.set_title("Grouped Bar Chart — Quarterly Revenue by Product Line")
ax.set_ylabel("Revenue ($k)")
ax.legend()
fig.savefig("images/grouped_bar_chart.png", bbox_inches="tight")
plt.close()

# --- Heatmap ---
data = rng.integers(0, 50, size=(7, 24))
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
hours = [str(h) for h in range(24)]
fig, ax = plt.subplots(figsize=(12, 4))
sns.heatmap(data, xticklabels=hours, yticklabels=days, cmap="YlOrRd", ax=ax)
ax.set_title("Heatmap — Support Tickets by Day and Hour")
ax.set_xlabel("Hour of Day")
fig.savefig("images/heatmap.png", bbox_inches="tight")
plt.close()

# --- Funnel Chart ---
stages = ["Visits", "Product Views", "Add to Cart", "Checkout", "Purchase"]
values = [10000, 6000, 3000, 1500, 800]
colors = sns.color_palette("Blues_r", len(stages))
fig, ax = plt.subplots()
max_val = values[0]
for i, (stage, val) in enumerate(zip(stages, values)):
    left = (max_val - val) / 2
    ax.barh(i, val, left=left, color=colors[i])
    ax.text(max_val / 2, i, f"{stage}: {val:,}", ha="center", va="center", color="white", fontsize=9)
ax.set_xlim(0, max_val)
ax.axis("off")
ax.set_title("Funnel Chart — E-commerce Conversion")
ax.invert_yaxis()
fig.savefig("images/funnel_chart.png", bbox_inches="tight")
plt.close()

print("All charts saved to images/")
