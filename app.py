# ==========================================
# PREDICTION APPLICATION
# ==========================================

import joblib
import pandas as pd

# ==========================================
# LOAD TRAINED MODEL
# ==========================================

model = joblib.load("wine_model.pkl")

print("\nWine Quality Prediction System")

# ==========================================
# USER INPUT
# ==========================================

fixed_acidity = float(input("Fixed Acidity: "))
volatile_acidity = float(input("Volatile Acidity: "))
citric_acid = float(input("Citric Acid: "))
residual_sugar = float(input("Residual Sugar: "))
chlorides = float(input("Chlorides: "))
free_sulfur_dioxide = float(input("Free Sulfur Dioxide: "))
total_sulfur_dioxide = float(input("Total Sulfur Dioxide: "))
density = float(input("Density: "))
pH = float(input("pH: "))
sulphates = float(input("Sulphates: "))
alcohol = float(input("Alcohol: "))

# ==========================================
# CREATE DATAFRAME
# ==========================================

sample_data = pd.DataFrame([[
    fixed_acidity,
    volatile_acidity,
    citric_acid,
    residual_sugar,
    chlorides,
    free_sulfur_dioxide,
    total_sulfur_dioxide,
    density,
    pH,
    sulphates,
    alcohol
]], columns=[
    'fixed acidity',
    'volatile acidity',
    'citric acid',
    'residual sugar',
    'chlorides',
    'free sulfur dioxide',
    'total sulfur dioxide',
    'density',
    'pH',
    'sulphates',
    'alcohol'
])

# ==========================================
# MAKE PREDICTION
# ==========================================

prediction = model.predict(sample_data)

print("\nPredicted Wine Quality:")
print(prediction[0])