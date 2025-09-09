import pandas as pd
from eda_utils.missing import plot_missing_heatmap, plot_missing_bar
import pytest

def test_plot_missing_heatmap_runs():
    df = pd.DataFrame({
        "a": [1, None, 3, 4],
        "b": [None, 2, 3, None],
        "c": [5, 6, 7, 8]
    })
    ax = plot_missing_heatmap(df)
    assert ax is not None

def test_plot_missing_bar_runs():
    df = pd.DataFrame({
        "a": [1, None, 3, 4],
        "b": [None, 2, 3, None],
        "c": [5, 6, 7, 8]
    })
    ax = plot_missing_bar(df)
    assert ax is not None

def test_plot_missing_bar_no_missing():
    df = pd.DataFrame({
        "a": [1, 2, 3, 4],
        "b": [5, 6, 7, 8]
    })
    with pytest.raises(ValueError):
        plot_missing_bar(df)
