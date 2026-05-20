import utils.session
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create charts folder
os.makedirs("charts", exist_ok=True)

# Read big dataset
df = pd.read_csv("logs.csv")

print("\n========= BIG DATA LOG ANALYSIS =========\n")

# Total logs
print("Total Logs:", len(df))

# Status analysis
print("\nStatus Code Counts:")
print(df["Status"].value_counts())

# Most visited pages
print("\nMost Visited Pages:")
print(df["Page"].value_counts())

# Top active IPs
print("\nTop Active IPs:")
print(df["IP"].value_counts().head(10))

# -----------------------------
# GRAPH 1 - Status Codes
# -----------------------------

df["Status"].value_counts().plot(kind="bar")

plt.title("HTTP Status Codes Analysis")
plt.xlabel("Status Code")
plt.ylabel("Count")

plt.savefig("charts/status_codes.png")

plt.close()

# -----------------------------
# GRAPH 2 - Pages
# -----------------------------

df["Page"].value_counts().plot(kind="pie", autopct='%1.1f%%')

plt.title("Website Traffic Distribution")

plt.ylabel("")

plt.savefig("charts/page_distribution.png")

plt.close()

print("\nCharts saved in charts folder!")