import pandas as pd
import matplotlib.pyplot as plt

# Read Excel file
df = pd.read_excel("students.xlsx")
# Create Bar Chart
plt.bar(df["Name"], df["Marks"])
# Title
plt.title("Student Marks")

# X and Y labels
plt.xlabel("Students")
plt.ylabel("Marks")

# Show graph
plt.show()