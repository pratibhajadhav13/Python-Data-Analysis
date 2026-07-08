import pandas as pd

# Sample student data
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "Marks": [85, 78, 92, 88, 76]
}

# Create DataFrame
df = pd.DataFrame(data)

print("Student Data")
print(df)

print("\nAverage Marks:", df["Marks"].mean())
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())
