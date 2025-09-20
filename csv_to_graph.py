# Simple CSV to Graph Plotter with GUI
# This script reads a CSV file with at least two columns and plots the first two columns.

import pandas as pd
import matplotlib.pyplot as plt
import os

def main():
    # Ask the user for the CSV file path
    csv_path = input("Enter the path to your CSV file: ").strip()
    
    # Check if file exists
    if not os.path.exists(csv_path):
        print("File not found. Please check the path and try again.")
        return

    try:
        # Read CSV file
        data = pd.read_csv(csv_path)

        # Ensure there are at least two columns
        if data.shape[1] < 2:
            print("CSV must have at least two columns for plotting.")
            return

        # Use first column as X-axis, second as Y-axis
        x_values = data.iloc[:, 0]
        y_values = data.iloc[:, 1]

        # Create the plot
        plt.figure()
        plt.plot(x_values, y_values, marker='o')
        plt.xlabel(data.columns[0])
        plt.ylabel(data.columns[1])
        plt.title("CSV Data Plot")

        # Show the plot in a GUI popup
        plt.show()

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
