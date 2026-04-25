import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import train_test_split
import joblib

# Better dataset (add more features)
data = {
    "area": [500, 800, 1000, 1200, 1500, 1800, 2000],
    "bedrooms": [1, 2, 2, 3, 3, 4, 4],
    "bathrooms": [1, 2, 2, 2, 3, 3, 4],
    "distance_metro": [5, 3, 2, 2, 1, 1, 0.5],
    "price": [2000000, 3500000, 4000000, 5000000, 6500000, 8000000, 9500000]
}

df = pd.DataFrame(data)

X = df.drop("price", axis=1)
y = df["price"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Better model
model = GradientBoostingRegressor(
    n_estimators=100,
    learning_rate=0.1,
    max_depth=3
)

model.fit(X_train, y_train)

# Save model
joblib.dump(model, "backend/model.pkl")

print("✅ Model trained & saved!")