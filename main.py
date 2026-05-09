import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

# Load data
df = pd.read_csv("pubg_train.csv")

# Select ONLY features we want in UI
features = [
    "kills",
    "walkDistance",
    "boosts",
    "weaponsAcquired",
    "damageDealt",
    "heals"
]

df = df.dropna(subset=["winPlacePerc"])

X = df[features]
y = df["winPlacePerc"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)
model.fit(X_train, y_train)

# Evaluate
preds = model.predict(X_test)
mae = mean_absolute_error(y_test, preds)
print("MAE:", mae)

# Save model
with open("pubg_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained & saved as pubg_model.pkl")

