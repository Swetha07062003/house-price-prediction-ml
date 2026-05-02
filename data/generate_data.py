import pandas as pd
import numpy as np

np.random.seed(42)

n = 500

data = {
    "area": np.random.randint(500, 4000, n),
    "bedrooms": np.random.randint(1, 6, n),
    "bathrooms": np.random.randint(1, 4, n),
    "floors": np.random.randint(1, 3, n),
    "age": np.random.randint(0, 30, n),
    "parking": np.random.randint(0, 3, n),
    "furnishing": np.random.choice(["furnished", "semi-furnished", "unfurnished"], n),
    "location": np.random.choice(["urban", "suburban", "rural"], n)
}

df = pd.DataFrame(data)

df["price"] = (
    df["area"] * 3000 +
    df["bedrooms"] * 500000 +
    df["bathrooms"] * 300000 +
    df["floors"] * 200000 +
    df["parking"] * 150000 -
    df["age"] * 10000 +
    np.random.randint(-200000, 200000, n)
)

df.to_csv("data/housing.csv", index=False)

print("Dataset created successfully!")
print(df.head())