import pandas as pd
from eda_utils.imbalance import plot_class_distribution
import pytest

def test_plot_class_distribution_bar():
    df = pd.DataFrame({"label": ["A", "B", "A", "B", "A"]})
    ax = plot_class_distribution(df, target="label", kind="bar")
    assert ax is not None

def test_plot_class_distribution_pie():
    df = pd.DataFrame({"label": ["yes", "no", "yes", "yes"]})
    wedges = plot_class_distribution(df, target="label", kind="pie")
    assert wedges is not None

def test_plot_class_distribution_invalid_column():
    df = pd.DataFrame({"label": ["A", "B"]})
    with pytest.raises(ValueError):
        plot_class_distribution(df, target="not_a_col")

def test_plot_class_distribution_invalid_kind():
    df = pd.DataFrame({"label": ["A", "B"]})
    with pytest.raises(ValueError):
        plot_class_distribution(df, target="label", kind="scatter")
