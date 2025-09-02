import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import requests

# Load dataset
df = pd.read_csv("weather.csv")
# See first 5 rows
print(df.head())
# General information
print(df.info())

# Statistics (mean, max, min, etc.)
print(df.describe())
# Average temperature
print("Average Temperature:", df["Temperature"].mean())


