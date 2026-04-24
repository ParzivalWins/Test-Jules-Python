# main.py
# Import the necessary libraries:
# - csv is used for reading CSV files.
# - matplotlib.pyplot is used for creating plots and visualizations.
# - io is used to treat a string as a file, making this example self-contained.
import csv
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


# --- 2. Load Data from CSV ---
# We use the built-in csv module to parse the data.
reader = csv.DictReader(csv_file_simulator)
data = list(reader)

# You can print the data to see how it has been structured.
print("--- Data loaded from CSV ---")
# Print header
print(f"{'':>3} {'Month':<6} {'Revenue':>7} {'Expenses':>8} {'Profit':>6}")
# Print rows (matching pandas default output style)
for i, row in enumerate(data):
    print(f"{i:>3} {row['Month']:<6} {row['Revenue']:>7} {row['Expenses']:>8} {row['Profit']:>6}")
print("\n")


# --- 3. Create a Plot ---
# We'll create a line plot to visualize revenue and expenses over time.

# Extract data for plotting
months = [row['Month'] for row in data]
revenue = [int(row['Revenue']) for row in data]
expenses = [int(row['Expenses']) for row in data]

# plt.figure() creates a figure object, which is the container for the plot.
# figsize=(10, 6) sets the width and height of the plot in inches.
plt.figure(figsize=(10, 6))

# plt.plot() draws the lines on the plot.
# We provide the x-axis data (months) and y-axis data (revenue).
# 'marker' adds a symbol at each data point (e.g., 'o' for a circle).
# 'label' provides a name for the line, which will be shown in the legend.
plt.plot(months, revenue, marker='o', linestyle='-', color='b', label='Revenue')
plt.plot(months, expenses, marker='s', linestyle='--', color='r', label='Expenses')

# --- 4. Customize and Display the Plot ---
# Adding titles and labels makes the plot easier to understand.
plt.title('Monthly Revenue and Expenses', fontsize=16)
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
