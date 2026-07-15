import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import joblib
import os

print("Loading dataset...")
df = pd.read_csv('DATASET/IBM-HR-Analytics-Employee-Attrition-and-Performance.csv')

# Features selected for the web app (top 10 for simplicity)
features = [
    'Age', 'MonthlyIncome', 'TotalWorkingYears', 'YearsAtCompany', 
    'DistanceFromHome', 'OverTime', 'JobRole', 'JobSatisfaction', 
    'EnvironmentSatisfaction', 'WorkLifeBalance'
]

X = df[features]
# Map Attrition to 1/0
y = df['Attrition'].apply(lambda x: 1 if x == 'Yes' else 0)

# Define preprocessing for numerical and categorical features
numeric_features = ['Age', 'MonthlyIncome', 'TotalWorkingYears', 'YearsAtCompany', 'DistanceFromHome', 'JobSatisfaction', 'EnvironmentSatisfaction', 'WorkLifeBalance']
categorical_features = ['OverTime', 'JobRole']

preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numeric_features),
        ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
    ])

# Create a modeling pipeline
print("Training Random Forest model...")
model = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier(n_estimators=100, random_state=42))
])

# Split and train
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model.fit(X_train, y_train)

# Accuracy
train_acc = model.score(X_train, y_train)
test_acc = model.score(X_test, y_test)
print(f"Train Accuracy: {train_acc:.4f}")
print(f"Test Accuracy: {test_acc:.4f}")

# Save the model
model_path = 'attrition_model.pkl'
joblib.dump(model, model_path)
print(f"Model saved to {model_path}!")
