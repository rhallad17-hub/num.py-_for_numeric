import pandas as pd
import numpy as np

df = pd.read_csv(r"C:\Users\nagar\Downloads\num.py.proj.csv")
data = df.to_numpy()
print(data)

print(df.columns.tolist())
#  To  Display Dataset Information..................................

print("Dataset Shape:")
print(data.shape)

print("Number of Rows:")
print(data.shape[0])

print("Number of Columns:")
print(data.shape[1])

print("Column Names:")
print(df.columns)

# Perform NumPy calculations
# Now we will calculate statistics using NumPy......................
  # Analyze Age 

Age = df["Age"].to_numpy()

print("Average Age:")
print(np.mean(Age))

print("Maximun Age:")
print(np.max(Age))

print("Meam Age:")
print(np.mean(Age))

print("Mim Age:")
print(np.min(Age))

# For purchase amount
purchase = df["Purchase_Amount"].to_numpy()

print("Average Purchase amt:")
print(np.average(purchase))

print("Total purchase:")
print(np.average(purchase))

print("max:")
print(np.max(purchase))

print("min:")
print(np.min(purchase))

# To Filter Customers Above Age 40 and total

age = df["Age"].to_numpy()

customers_above_40 = age[age > 40]

print("Customers Above Age 40:")
print(customers_above_40)

print(np.sum(age>40))

#  Save Analysis Results

results = pd.DataFrame({
    "Metric": ["Mean Age", "Maximum Age", "Minimum Age"],
    "Value": [
        np.mean(age),
        np.max(age),
        np.min(age)
    ]
})

results.to_csv(
    r"C:\Users\nagar\Downloads\numpy_analysis_results.csv",
    index=False
)

print("NumPy Analysis Results Saved Successfully!")


