from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load Dataset
data = load_iris()

X = data.data
y = data.target

# Create Model
model = RandomForestClassifier()

# Train Model
model.fit(X, y)

# Save Model
joblib.dump(model, "model.pkl")

print("Model Saved Successfully")