# main.py
# Import the necessary libraries:
# - pandas is used for data manipulation and reading CSV files.
# - matplotlib.pyplot is used for creating plots and visualizations.
# - io is used to treat a string as a file, making this example self-contained.
import pandas as pd
import matplotlib.pyplot as plt
import io

# --- 1. Prepare Sample Data ---
# In a real-world scenario, you would have a CSV file (e.g., 'sales_data.csv').
# To make this script runnable on its own, we'll create a string that
# mimics the content of a CSV file.
csv_data = """Month,Revenue,Expenses,Profit
Jan,5000,3200,1800
Feb,5500,3400,2100
Mar,6200,3800,2400
Apr,5800,3500,2300
May,6500,4100,2400
Jun,7100,4300,2800
"""

# Use io.StringIO to allow pandas to read the string as if it were a file.
# If you have a real CSV file, you would skip this and the string above,
# and instead use: df = pd.read_csv('your_file_name.csv')
csv_file_simulator = io.StringIO(csv_data)


# --- 2. Load Data into a pandas DataFrame ---
# A DataFrame is a 2D labeled data structure, like a spreadsheet.
# We use read_csv to parse the data into a DataFrame.
df = pd.read_csv(csv_file_simulator)

# You can print the DataFrame to see how pandas has structured the data.
print("--- Data loaded from CSV ---")
print(df)
print("\n")


# --- 3. Create a Plot ---
# We'll create a line plot to visualize revenue and expenses over time.

# plt.figure() creates a figure object, which is the container for the plot.
# figsize=(10, 6) sets the width and height of the plot in inches.
plt.figure(figsize=(10, 6))

# plt.plot() draws the lines on the plot.
# We provide the x-axis data (df['Month']) and y-axis data (df['Revenue']).
# 'marker' adds a symbol at each data point (e.g., 'o' for a circle).
# 'label' provides a name for the line, which will be shown in the legend.
plt.plot(df['Month'], df['Revenue'], marker='o', linestyle='-', color='b', label='Revenue')
plt.plot(df['Month'], df['Expenses'], marker='s', linestyle='--', color='r', label='Expenses')
plt.plot(df['Month'], df['Profit'], marker='^', linestyle='-.', color='g', label='Profit')

# --- 4. Customize and Display the Plot ---
# Adding titles and labels makes the plot easier to understand.
plt.title('Monthly Revenue, Expenses, and Profit', fontsize=16)
plt.xlabel('Month', fontsize=12)
plt.ylabel('Amount (in USD)', fontsize=12)

# plt.grid(True) adds a grid to the background for better readability.
plt.grid(True, linestyle=':', alpha=0.6)

# plt.legend() displays the legend, which identifies each line on the plot.
plt.legend()

# plt.tight_layout() adjusts plot parameters for a tight layout.
plt.tight_layout()

# plt.show() displays the final plot.
# This will open a window showing your diagram.
print("--- Generating Plot ---")
plt.show()
print("--- Plot window closed ---")
