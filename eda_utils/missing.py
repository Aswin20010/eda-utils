import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def plot_missing_heatmap(df: pd.DataFrame, figsize=(10, 6), save_path: str = None):
    """
    Plot a heatmap of missing values in the DataFrame.
    
    Args:
        df (pd.DataFrame): Input DataFrame
        figsize (tuple): Figure size
        
    Returns:
        matplotlib.axes._axes.Axes: The Axes object
    """
    plt.figure(figsize=figsize)
    ax = sns.heatmap(df.isnull(), cbar=False, cmap=["#f0f0f0", "#1a1a1a"])
    plt.title("Missing Data Heatmap", fontsize=14, pad=12)
    plt.xlabel("Columns")
    plt.ylabel("Rows")
    plt.tight_layout()

    if save_path:
        parent = os.path.dirname(save_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    return ax


def plot_missing_bar(df: pd.DataFrame, figsize=(10, 6), color="tomato", save_path: str = None):
    """
    Plot bar chart of missing value percentages per column.
    
    Args:
        df (pd.DataFrame): Input DataFrame
        figsize (tuple): Figure size
        color (str): Bar color
    
    Returns:
        matplotlib.axes._axes.Axes: The Axes object
    """
    missing_percent = df.isnull().mean() * 100
    missing_percent = missing_percent[missing_percent > 0].sort_values(ascending=False)

    if missing_percent.empty:
        raise ValueError("No missing values in DataFrame.")

    plt.figure(figsize=figsize)
    ax = missing_percent.plot(kind="bar", color=color)
    plt.title("Missing Data Percentage per Column", fontsize=14, pad=12)
    plt.ylabel("Percentage (%)")
    plt.xlabel("Columns")
    plt.tight_layout()

    if save_path:
        parent = os.path.dirname(save_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    return ax
