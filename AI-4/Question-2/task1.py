import pandas as pd

# Creating a small sample dataset instead of reading CSV
data = {
    "quantity": [10, 5, 3, 20],
    "price": [50, 200, 100, 20]
}

df = pd.DataFrame(data)

df["total"] = df["quantity"] * df["price"]

filtered = df[df["total"] > 500]

print(filtered)
