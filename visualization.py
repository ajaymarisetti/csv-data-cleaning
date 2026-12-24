import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("cleaned_employees.csv")

# Set chart size
plt.figure(figsize=(8, 5))

# Create bar chart
bars = plt.bar(df["Name"], df["Salary"],
               color=["blue", "green", "orange", "red"])

# Add salary values above each bar
plt.bar_label(bars, fmt="{:,.0f}", padding=5)

# Add title and axis labels
plt.title("Employee Salary Analysis", fontsize=16)
plt.xlabel("Employee Name")
plt.ylabel("Salary (INR)")

# Add space above bars
plt.ylim(0, 45000)

# Adjust layout
plt.tight_layout()

# Save chart as PNG
plt.savefig("employee_salary.png", dpi=300)

# Display chart
plt.show()