# 💓 AI Heart Health Risk Predictor — Heart Disease Risk Predictor

A full-stack web application that predicts heart disease risk using trained machine learning models. Users can either manually enter their medical parameters or upload a medical report (PDF/image) which is read by Claude AI to extract values automatically.

---

## 🖥️ Tech Stack

| Layer     | Technology |
|-----------|-----------|
| Frontend  | React.js  |
| Backend   | Python, FastAPI |
| ML Models | XGBoost, ANN (Keras) |
| AI Extraction | Claude claude-sonnet-4-20250514 (Anthropic API) |
| PDF Reading | pdfplumber |

---

## 📁 Project Structure

```
heart-risk-app/
│
├── backend/
│   ├── main.py              → FastAPI server (all API routes + prediction logic)
│   ├── requirements.txt     → Python dependencies
│   ├── ann_model.keras      → Trained ANN model (you provide this)
│   ├── scaler.pkl           → Feature scaler (you provide this)
│   └── xgb_model.pkl        → Trained XGBoost model (you provide this)
│
├── frontend/
│   ├── public/
│   │   └── index.html       → HTML entry point
│   ├── src/
│   │   ├── App.js           → Main React component (UI + logic)
│   │   ├── App.css          → All styles
│   │   └── index.js         → React entry point
│   └── package.json         → Node dependencies
│
└── README.md
```

---

## ⚙️ Setup & Installation

### Prerequisites
Make sure you have these installed on your Mac:
- **Python 3.9–3.13** (Note: TensorFlow does not support Python 3.14 yet)
- **Node.js** (v18 or later) — download from [nodejs.org](https://nodejs.org)
- **VS Code** — recommended editor

---

### Step 1 — Copy Your Model Files

Place your trained model files inside the `backend/` folder:

```
ann_model.keras   →   heart-risk-app/backend/ann_model.keras
scaler.pkl        →   heart-risk-app/backend/scaler.pkl
xgb_model.pkl     →   heart-risk-app/backend/xgb_model.pkl
```

---

### Step 2 — Set Up the Backend

Open a terminal in VS Code (`Ctrl + ~`) and run:

```bash
cd heart-risk-app/backend

# Create a virtual environment
python3 -m venv venv

# Activate it (you will see "(venv)" appear in terminal)
source venv/bin/activate

# Install all required packages
pip install -r requirements.txt

# Start the backend server
uvicorn main:app --reload --port 8000
```

You should see:
```
✅ XGBoost model loaded
✅ Scaler ready (built-in normalization)
INFO: Uvicorn running on http://127.0.0.1:8000
```

Test it by opening this in your browser: http://localhost:8000
You should see: {"message": "Heart Risk API is running 💓"}

---

### Step 3 — Set Up the Frontend

Open a **new terminal tab** (keep the backend running) and run:

```bash
cd heart-risk-app/frontend

# Install React dependencies
npm install

# Install axios (for API calls)
npm install axios

# Start the React app
npm start
```

Your browser will automatically open http://localhost:3000 🎉

---

## 🚀 How to Use

### Option A — Manual Parameters
1. Click the **"Enter Parameters"** tab
2. Fill in all 13 medical fields (hover over any field to see what it means)
3. Click **"🔬 Predict Heart Risk"**
4. View your risk percentage, risk level, and any flagged conditions

### Option B — Upload Medical Report
1. Click the **"Upload Report"** tab
2. Enter your **Anthropic API key** (get one free at console.anthropic.com)
3. Upload your report — supports **PDF, JPG, PNG, TXT**
4. Click **"🤖 Extract with AI & Predict"**
5. Claude AI reads your report, extracts the relevant values, and runs the prediction

---

## 📊 Input Parameters Explained

| Parameter | What It Means | Typical Range |
|-----------|--------------|---------------|
| Age | Patient age | 20–80 years |
| Sex | Biological sex | Male / Female |
| CP | Chest pain type | 0=Typical Angina, 1=Atypical, 2=Non-Anginal, 3=Asymptomatic |
| Trestbps | Resting blood pressure | 90–200 mmHg |
| Chol | Total cholesterol | 120–600 mg/dL |
| FBS | Fasting blood sugar > 120 mg/dL | Yes / No |
| RestECG | Resting ECG result | 0=Normal, 1=ST-T Abnormality, 2=LV Hypertrophy |
| Thalach | Maximum heart rate achieved | 70–220 bpm |
| Exang | Exercise-induced angina | Yes / No |
| Oldpeak | ST depression (exercise vs rest) | 0–6 |
| Slope | Slope of peak exercise ST segment | 0=Upsloping, 1=Flat, 2=Downsloping |
| CA | Number of major vessels (fluoroscopy) | 0–3 |
| Thal | Thalassemia type | 0=Normal, 1=Fixed Defect, 2=Reversible Defect |

---

## 🔬 How Prediction Works

1. Your 13 input values are sent to the FastAPI backend
2. Features are normalized using mean and std values from the training dataset
3. The **XGBoost model** outputs a probability of heart disease (0 to 1)
4. This is converted to a percentage and risk level:

| Risk Level | Percentage | Meaning |
|------------|-----------|---------|
| 🟢 Low | 0% – 30% | Heart indicators look healthy |
| 🟡 Moderate | 30% – 60% | Some risk factors present — see a doctor |
| 🔴 High | 60% – 100% | Significant risk — consult a cardiologist urgently |

5. A rule-based engine checks your values against clinical thresholds to flag possible conditions like Hypertension, Arrhythmia, Coronary Artery Disease, etc.

---

## 🤖 AI Report Extraction

When you upload a report, Claude AI reads it intelligently:

- Works with any hospital or lab report format
- Handles scanned images (JPG/PNG) as well as text-based PDFs
- Understands medical context — e.g. "BP 120/80" uses 120 (systolic)
- Uses Total Cholesterol from lipid panels
- Falls back to safe default values for anything not found in the report
- Shows a notes summary of what was found vs what was defaulted

---

## 🌐 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/predict` | Predict from JSON parameters |
| POST | `/predict-from-report` | Upload file, extract with AI, predict |

### Example /predict request body:
```json
{
  "age": 55,
  "sex": 1,
  "cp": 2,
  "trestbps": 145,
  "chol": 265,
  "fbs": 0,
  "restecg": 1,
  "thalach": 140,
  "exang": 1,
  "oldpeak": 2.3,
  "slope": 1,
  "ca": 1,
  "thal": 2
}
```

### Example response:
```json
{
  "risk_percentage": 74.3,
  "risk_level": "High",
  "risk_color": "red",
  "model_used": "XGBoost",
  "diseases": [
    {
      "name": "Coronary Artery Disease",
      "reason": "High cholesterol or blood pressure causes plaque buildup in arteries..."
    }
  ]
}
```

---

## 🛠️ Troubleshooting

| Problem | Solution |
|---------|----------|
| Cannot connect to backend | Make sure uvicorn is running in the first terminal tab |
| XGBoost model not loaded | Check xgb_model.pkl is inside the backend/ folder |
| ANTHROPIC_API_KEY not set | Enter your API key in the Upload tab input field |
| No text found in PDF | If it is a scanned PDF, export as JPG/PNG and upload that instead |
| npm: command not found | Install Node.js from nodejs.org |
| Module not found | Run pip install -r requirements.txt with venv activated |
| TensorFlow not loading | TF does not support Python 3.14 yet — app runs on XGBoost only |

---

## 📦 Python Dependencies

```
fastapi          → Web framework for the API
uvicorn          → Server to run FastAPI
numpy            → Numerical computations
scikit-learn     → ML utilities
xgboost          → XGBoost model loading and prediction
pdfplumber       → Extract text from PDF reports
PyPDF2           → PDF fallback reader
python-multipart → Handle file uploads in FastAPI
httpx            → Make async HTTP calls to Claude API
h5py             → Read .keras model files
```

---

## ⚕️ Medical Disclaimer

This application is built for **educational and demonstration purposes only**. It is not a substitute for professional medical advice, diagnosis, or treatment. The predictions are based on a statistical model trained on a public dataset and may not reflect individual health conditions accurately. Always consult a qualified cardiologist or healthcare professional for medical decisions.

---

## 👨‍💻 Author

Built by **Pulkit** — a beginner ML project combining heart disease prediction with a modern full-stack web interface.

---

## 📄 Dataset

Trained on the [UCI Heart Disease Dataset](https://archive.ics.uci.edu/ml/datasets/Heart+Disease) — 303 patient records with 13 clinical features.
