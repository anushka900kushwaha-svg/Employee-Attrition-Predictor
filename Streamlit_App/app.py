from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd
import os

app = Flask(__name__)

# Load the trained model
# Check local directory, parent Model directory, or relative to script directory
script_dir = os.path.dirname(os.path.abspath(__file__))
possible_paths = [
    'attrition_model.pkl',
    os.path.join(script_dir, 'attrition_model.pkl'),
    os.path.join(os.path.dirname(script_dir), 'Model', 'attrition_model.pkl'),
    os.path.join(script_dir, '..', 'Model', 'attrition_model.pkl')
]

model = None
for path in possible_paths:
    if os.path.exists(path):
        model = joblib.load(path)
        break


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if not model:
        return jsonify({'error': 'Model not found. Please train the model first.'}), 500

    try:
        data = request.json
        
        # Convert incoming JSON to DataFrame
        df = pd.DataFrame([data])
        
        # Ensure numerical columns are numeric
        numeric_cols = ['Age', 'MonthlyIncome', 'TotalWorkingYears', 'YearsAtCompany', 'DistanceFromHome', 'JobSatisfaction', 'EnvironmentSatisfaction', 'WorkLifeBalance']
        for col in numeric_cols:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col])

        # Predict
        prediction = model.predict(df)[0]
        probability = model.predict_proba(df)[0][1] # Probability of Attrition (Class 1)

        result = 'Leave' if prediction == 1 else 'Stay'
        
        return jsonify({
            'prediction': result,
            'probability': float(probability)
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
