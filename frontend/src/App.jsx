import { useState } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [formData, setFormData] = useState({
    age: '', sex: '', cp: '', trestbps: '', chol: '', fbs: '',
    restecg: '', thalach: '', exang: '', oldpeak: '', slope: '', ca: '', thal: ''
  });
  
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    try {
      // Send data to Flask backend
    // Change this line:
const response = await axios.post('http://localhost:5001/predict', formData);
      setResult(response.data);
    } catch (err) {
      setError('Failed to connect to the prediction engine. Is the backend running?');
      console.error(err);
    }
    setLoading(false);
  };

  return (
    <div className="container">
      <h1>AI Heart Health Predictor</h1>
      <p>Enter patient report details to generate an intelligent health assessment.</p>

      <div className="layout">
        <form onSubmit={handleSubmit} className="input-form">
          {Object.keys(formData).map((key) => (
            <div className="form-group" key={key}>
              <label>{key.toUpperCase()}</label>
              <input
                type="number"
                step="any"
                name={key}
                value={formData[key]}
                onChange={handleChange}
                required
                placeholder={`Enter ${key}`}
              />
            </div>
          ))}
          <button type="submit" disabled={loading}>
            {loading ? 'Analyzing...' : 'Generate AI Report'}
          </button>
        </form>

        {error && <div className="error">{error}</div>}

        {result && (
          <div className="results-panel">
            <h2>Diagnostic Report</h2>
            <div className="metric">
              <h3>Overall Heart Health</h3>
              <div className="percentage">{result.health_percentage}%</div>
            </div>
            
            <div className="findings">
              <h3>Possible Conditions</h3>
              <ul>
                {result.diseases.map((disease, idx) => (
                  <li key={idx}>{disease}</li>
                ))}
              </ul>

              <h3>Recommended Remedies</h3>
              <ul>
                {result.remedies.map((remedy, idx) => (
                  <li key={idx}>{remedy}</li>
                ))}
              </ul>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;