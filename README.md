# EDA Utils 📊

![ci](https://img.shields.io/badge/tests-passing-brightgreen)
![license](https://img.shields.io/badge/license-MIT-blue)

Tiny, production-style Python package with reusable visualization utilities for **Exploratory Data Analysis (EDA):**

- 📈 Correlation heatmaps (Pearson, Spearman, Kendall)
- 🕳️ Missing data visualizations (heatmap + bar chart)
- ⚖️ Class imbalance plots (bar + pie)
- 💾 Save plots directly as PNG/PDF via `save_path`

---

## Install (editable)
```bash
pip install -e ".[dev]"
```

## Quickstart
```
import pandas as pd
import matplotlib.pyplot as plt
from eda_utils.correlation import plot_heatmap
from eda_utils.missing import plot_missing_heatmap, plot_missing_bar
from eda_utils.imbalance import plot_class_distribution

# Sample dataset
df = pd.DataFrame({
    "Age": [25, None, 35, 40, 45],
    "Salary": [50, 60, None, 80, 90],
    "Experience": [1, 3, None, 7, 9],
    "label": ["yes", "no", "yes", "yes", "no"]
})

# Correlation heatmap
plot_heatmap(df, save_path="outputs/corr_heatmap.png")
plt.show()

# Missing data plots
plot_missing_heatmap(df, save_path="outputs/missing_heatmap.png")
plt.show()

plot_missing_bar(df, save_path="outputs/missing_bar.png")
plt.show()

# Class distribution plots
plot_class_distribution(df, target="label", kind="bar", save_path="outputs/class_bar.png")
plt.show()
```
