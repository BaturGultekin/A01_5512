import pandas as pd
from sklearn.datasets import fetch_california_housing

# Load California Housing dataset
housing = fetch_california_housing(as_frame=True)

# Features + target as a single DataFrame
df = housing.frame

# Quick check
print(df.head())
print(df.shape)

from pathlib import Path
import matplotlib.pyplot as plt

#Creating the boxplots for data set
#Columns to plot
cols = ["MedInc", "HouseAge", "AveRooms", "MedHouseVal"]

#Creatinng a 2x2 boxplots figure
fig, axes = plt.subplots(2,2, figsize=(10,8))
axes = axes.flatten()

for ax, col in zip(axes, cols):
    df.boxplot(column=col, ax=ax)
    ax.set_title(f"Boxplot of {col}")
    ax.set_xlabel("")
    ax.set_ylabel(col)

fig.suptitle("California Housing Dataset Boxplots", fontsize=16)
plt.tight_layout()

#Saving the figure
plt.savefig("figs/boxplot.png", dpi=300)
plt.close()