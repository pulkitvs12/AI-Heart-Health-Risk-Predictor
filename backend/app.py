from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import pickle

app = Flask(__name__)
# Enable CORS so our React frontend can communicate with this API
CORS(app)

# Load your pre-trained model and scaler
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)
with open('scaler.pkl', 'rb') as f:
    scaler = pickle.load(f)

# The exact 13 features your XGBoost model expects based on your dataframe
FEATURES = [
    'age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 
    'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal'
]

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        
        # Convert incoming JSON to a Pandas DataFrame with strict column ordering
        df = pd.DataFrame([data], columns=FEATURES)
        df = df.astype(float)
        
        # Scale the features
        scaled_data = scaler.transform(df)
        
        # Predict probability. XGBoost predict_proba returns [prob_class_0, prob_class_1]
        # Assuming Class 1 = Risk of Heart Disease
        probabilities = model.predict_proba(scaled_data)[0]
        disease_probability = probabilities[1]
        
        # Calculate overall heart health percentage
        health_percentage = (1 - disease_probability) * 100
        
        # Dynamic logic for diseases and remedies based on risk severity
        if disease_probability > 0.70:
            diseases = ["High Risk of Coronary Artery Disease (CAD)", "Potential Myocardial Ischemia"]
            remedies = [
                "Immediate consultation with a cardiologist",
                "Strict adherence to a low-sodium, low-cholesterol diet",
                "Start prescribed medicinal therapy (e.g., Statins/Beta-blockers as directed by a doctor)"
            ]
        elif disease_probability > 0.40:
            diseases = ["Elevated Stress / Early signs of Ischemia", "Hypertension-related strain"]
            remedies = [
                "Incorporate daily cardiovascular exercise",
                "Adopt the DASH diet to manage blood pressure",
                "Implement stress management and regular monitoring"
            ]
        else:
            diseases = ["No severe anomalies detected"]
            remedies = [
                "Maintain a balanced, nutrient-rich diet",
                "Continue routine health check-ups annually",
                "Engage in at least 150 minutes of moderate exercise weekly"
            ]

        return jsonify({
            'health_percentage': round(health_percentage, 1),
            'disease_risk': round(disease_probability * 100, 1),
            'diseases': diseases,
            'remedies': remedies
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)