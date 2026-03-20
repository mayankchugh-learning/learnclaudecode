"""Module for creating example pandas DataFrames."""

import pandas as pd


def create_sample_dataframe() -> pd.DataFrame:
    """Create a sample DataFrame with 3 columns and 5 rows.

    Returns:
        pd.DataFrame: A DataFrame with columns 'name', 'age', and 'score'.
    """
    data = {
        "name": ["Alice", "Bob", "Charlie", "Diana", "Eve"],
        "age": [25, 30, 35, 28, 22],
        "score": [88.5, 92.0, 75.3, 95.1, 81.7],
    }
    return pd.DataFrame(data)


if __name__ == "__main__":
    df = create_sample_dataframe()
    print(df)
