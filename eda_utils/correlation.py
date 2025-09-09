import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

def plot_heatmap(df: pd.DataFrame, method: str = "pearson", figsize=(10, 8), cmap="coolwarm", save_path: str = None):
    """
    Plot a correlation heatmap for numeric columns in a DataFrame.

    Args:
        df (pd.DataFrame): Input DataFrame
        method (str): Correlation method - 'pearson', 'spearman', or 'kendall'
        figsize (tuple): Figure size
        cmap (str): Colormap for heatmap
        save_path (str): If provided, saves the plot to this path

    Returns:
        matplotlib.axes._axes.Axes: The Axes object with the heatmap
    """
    numeric_df = df.select_dtypes(include=["number"])
    if numeric_df.empty:
        raise ValueError("No numeric columns available for correlation heatmap.")

    corr = numeric_df.corr(method=method)

    plt.figure(figsize=figsize)
    ax = sns.heatmap(corr, annot=True, cmap=cmap, fmt=".2f", square=True)
    plt.title(f"Correlation Heatmap ({method.title()})", fontsize=14, pad=12)
    plt.tight_layout()

    if save_path:
        # ✅ Ensure parent directory exists
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    return ax
