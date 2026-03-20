import pandas as pd

def main():
    # Create a DataFrame with 3 columns and 5 rows
    df = pd.DataFrame({
        'column_1': [1, 2, 3, 4, 5],
        'column_2': ['a', 'b', 'c', 'd', 'e'],
        'column_3': [10.1, 20.2, 30.3, 40.4, 50.5]
    })

    print(df)

    # Optional: Save to file
    df.to_csv('data.csv', index=False)
    print("\nDataFrame saved to 'data.csv'")


if __name__ == "__main__":
    main()
