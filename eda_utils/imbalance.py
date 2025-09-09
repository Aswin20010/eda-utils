import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def plot_class_distribution(df: pd.DataFrame, target: str, kind: str = "bar", figsize=(8, 6), palette="pastel", save_path: str = None):
    """
    Plot the class distribution for a target column.

    Args:
        df (pd.DataFrame): Input DataFrame
        target (str): Target column name
        kind (str): 'bar' or 'pie'
        figsize (tuple): Figure size
        palette (str): Color palette for Seaborn

    Returns:
        matplotlib.axes._axes.Axes or matplotlib.patches.Wedge: The Axes/Pie object
    """
    if target not in df.columns:
        raise ValueError(f"Column '{target}' not found in DataFrame.")

    counts = df[target].value_counts()

    if kind == "bar":
        plt.figure(figsize=figsize)
        ax = sns.barplot(x=counts.index, y=counts.values, palette=palette)
        plt.title(f"Class Distribution: {target}", fontsize=14, pad=12)
        plt.ylabel("Count")
        plt.xlabel("Class")
        plt.tight_layout()

        if save_path:
            parent = os.path.dirname(save_path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            plt.savefig(save_path, dpi=300, bbox_inches="tight")

        return ax

    elif kind == "pie":
        plt.figure(figsize=figsize)
        wedges, texts, autotexts = plt.pie(
            counts.values,
            labels=counts.index,
            autopct="%1.1f%%",
            colors=sns.color_palette(palette, len(counts)),
            startangle=140
        )
        plt.title(f"Class Distribution: {target}", fontsize=14, pad=12)
        plt.tight_layout()

        if save_path:
            parent = os.path.dirname(save_path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            plt.savefig(save_path, dpi=300, bbox_inches="tight")

        return wedges

    else:
        raise ValueError("Invalid kind. Choose 'bar' or 'pie'.")
