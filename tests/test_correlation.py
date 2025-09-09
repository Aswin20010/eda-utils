import pandas as pd
from eda_utils.correlation import plot_heatmap

def test_plot_heatmap_runs():
    df = pd.DataFrame({
        "a": [1, 2, 3, 4],
        "b": [2, 4, 6, 8],
        "c": [5, 7, 9, 11]
    })
    ax = plot_heatmap(df)
    assert ax is not None
