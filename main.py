# main.py
import pandas as pd
import matplotlib.pyplot as plt
import io

def load_data_from_string(csv_data_string):
    """Loads data from a CSV string into a pandas DataFrame."""
    csv_file_simulator = io.StringIO(csv_data_string)
    df = pd.read_csv(csv_file_simulator)
    print("--- Data loaded from CSV ---")
    print(df)
    print("\n")
    return df

def create_and_save_plot(df, filename="sales_plot.png"):
    """Creates a plot from a DataFrame and saves it to a file."""
    plt.figure(figsize=(10, 6))
    plt.plot(df['Month'], df['Revenue'], marker='o', linestyle='-', color='b', label='Revenue')
    plt.plot(df['Month'], df['Expenses'], marker='s', linestyle='--', color='r', label='Expenses')
    plt.title('Monthly Revenue and Expenses', fontsize=16)
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Amount (in USD)', fontsize=12)
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend()
    plt.tight_layout()

    print(f"--- Saving Plot to {filename} ---")
    plt.savefig(filename)
    print("--- Plot saved successfully ---")
    # plt.show() is commented out to prevent blocking in non-interactive environments
    # plt.show()

def main():
    """Main function to run the data analysis and plotting."""
    csv_data = """Month,Revenue,Expenses,Profit
Jan,5000,3200,1800
Feb,5500,3400,2100
Mar,6200,3800,2400
Apr,5800,3500,2300
May,6500,4100,2400
Jun,7100,4300,2800
"""

    data_df = load_data_from_string(csv_data)
    create_and_save_plot(data_df)

if __name__ == "__main__":
    main()
