# ==========================================
# TRAINING SCRIPT
# ==========================================

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# ==========================================
# LOAD DATASET
# ==========================================

df = pd.read_csv("WineQT.csv")

# Remove ID column
if 'Id' in df.columns:
    df = df.drop('Id', axis=1)

# ==========================================
# FEATURES AND TARGET
# ==========================================

X = df.drop('quality', axis=1)
y = df['quality']

# ==========================================
# SPLIT DATA
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# ==========================================
# CREATE MODEL
# ==========================================

model = RandomForestClassifier()

# ==========================================
# TRAIN MODEL
# ==========================================

model.fit(X_train, y_train)

# ==========================================
# TEST MODEL
# ==========================================

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:")
print(accuracy)

# ==========================================
# SAVE MODEL
# ==========================================

joblib.dump(model, "wine_model.pkl")

print("\nModel Saved Successfully!")