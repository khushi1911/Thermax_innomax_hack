# Thermax_innomax_hack
internshala thermax innomax competition 
# ThermaSense AI
### AI-Driven Industrial Energy Optimisation & Climate Resilience

An AI-powered industrial intelligence platform designed to monitor boiler performance, forecast energy demand, detect operational inefficiencies, assess climate-related infrastructure risks and provide actionable energy optimisation recommendations.

---

## 1. Overview

Industrial plants face increasing challenges related to excessive energy consumption, boiler inefficiencies, rising fuel costs, carbon emissions and climate-related infrastructure vulnerabilities.

Traditional monitoring systems often focus on historical measurements and lack predictive capabilities.

**ThermaSense AI** addresses these challenges through an integrated software-first platform combining machine learning, industrial sensor analytics, climate-risk assessment and energy optimisation.

The platform uses simulated industrial sensor data and environmental datasets to demonstrate predictive monitoring and decision-support capabilities without requiring physical IoT hardware.

---

## 2. Problem Statement

Industrial facilities require better ways to:

- Monitor industrial boiler performance.
- Forecast future energy demand.
- Identify abnormal equipment behaviour.
- Detect operational inefficiencies.
- Evaluate climate-related infrastructure risks.
- Reduce fuel consumption and operational costs.
- Track carbon emissions and potential savings.

ThermaSense AI aims to bring these capabilities together in one intelligent platform.

---

## 3. Key Features

### A. Industrial Energy Monitoring
- Industrial sensor data processing.
- Boiler temperature and pressure monitoring.
- Steam and fuel consumption analysis.
- Energy consumption analytics.
- Fuel cost and CO₂ emission tracking.

### B. AI-Based Energy Forecasting
- XGBoost-based energy demand forecasting.
- Historical sensor data analysis.
- Feature engineering and preprocessing.
- Predictive energy consumption insights.

### C. Anomaly Detection
- Isolation Forest-based anomaly detection.
- Identification of unusual operating patterns.
- Detection of potential equipment inefficiencies.
- Operational monitoring support.

### D. Climate & Infrastructure Intelligence
- Industrial asset-level climate-risk assessment.
- Flood vulnerability analysis.
- Extreme heat exposure assessment.
- Coastal vulnerability analysis.
- Geospatial infrastructure visualisation.
- Climate-risk mitigation recommendations.

### E. Energy Optimisation
- Fuel and steam efficiency analysis.
- Identification of relatively inefficient operating periods.
- Rule-based optimisation recommendations.
- Estimated fuel-cost savings.
- Estimated CO₂ reduction scenarios.

### F. Industrial Analytics
- Historical energy analytics.
- Fuel consumption tracking.
- Operational performance insights.
- Prediction history storage.

---

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | XGBoost, Scikit-learn |
| Anomaly Detection | Isolation Forest |
| Backend Framework | FastAPI |
| Database | SQLite |
| Model Storage | Joblib |
| API Testing | Pytest, FastAPI TestClient |
| Development Environment | Google Colab |

### Additional Technologies
- Streamlit and Plotly for dashboard development.
- Folium / Leaflet for interactive geographical visualisation.
- GeoPandas for geospatial analysis.
- MQTT for optional simulated IoT communication.

---

## 5. System Architecture

The platform follows a modular architecture:

```text
       Industrial Sensor Data
                 |
                 v
       Data Preprocessing
                 |
                 v
        Feature Engineering
                 |
                 v
          SQLite Database
                 |
        +--------+--------+
        |        |        |
        v        v        v
      XGBoost  Isolation  Climate
      Forecast Forest    Assessment
        |        |        |
        +--------+--------+
                 |
                 v
       Energy Optimisation
                 |
                 v
              FastAPI
                 |
                 v
         Frontend Dashboard
                 |
                 v
       Industrial Intelligence
```

---

## 6. Backend Modules

The backend is organised into separate modules for maintainability and integration.

| Module | Responsibility |
|---|---|
| Forecasting | Predicts energy consumption using XGBoost |
| Anomaly Detection | Identifies unusual sensor patterns |
| Climate Risk | Evaluates industrial infrastructure vulnerabilities |
| Optimisation | Generates energy-efficiency recommendations |
| Database | Stores industrial data and prediction history |
| FastAPI | Exposes backend functionalities through REST APIs |

---

## 7. Project Structure

```text
Thermax_innomax_hack/
│
├── backend/
│   │
│   ├── app/
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── forecasting.py
│   │   ├── anomaly_detection.py
│   │   ├── climate_risk.py
│   │   └── optimisation.py
│   │
│   ├── models/
│   │   ├── xgb_energy_model.pkl
│   │   ├── xgb_features.pkl
│   │   ├── isolation_forest.pkl
│   │   └── anomaly_features.pkl
│   │
│   ├── data/
│   │   ├── processed_data.csv
│   │   ├── industrial_assets.csv
│   │   └── thermasense.db
│   │
│   ├── notebooks/
│   │   ├── 01_xgboost_energy_forecasting.ipynb
│   │   ├── 02_isolation_forest_anomaly_detection.ipynb
│   │   ├── 03_climate_risk_assessment.ipynb
│   │   ├── 04_energy_optimisation.ipynb
│   │   └── 05_backend_integration_and_testing.ipynb
│   │
│   ├── tests/
│   │   └── test_api.py
│   │
│   └── requirements.txt
│
└── README.md
```

---

## 8. Installation and Setup

### Prerequisites

- Python 3.10 or higher.
- Git.
- pip.
- Access to the project datasets.
- Trained machine learning model files.

### Step 1: Clone the repository

```bash
git clone https://github.com/khushi1911/Thermax_innomax_hack.git
```

### Step 2: Navigate to the backend

```bash
cd Thermax_innomax_hack/backend
```

### Step 3: Create a virtual environment

```bash
python3 -m venv venv
```

Activate the environment:

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Verify project files

Ensure that the following files are available:

- `data/processed_data.csv`
- `data/industrial_assets.csv`
- `models/xgb_energy_model.pkl`
- `models/xgb_features.pkl`
- `models/isolation_forest.pkl`
- `models/anomaly_features.pkl`

The trained model artifacts must be supplied separately if they are not included in the repository.

### Step 6: Start the FastAPI server

From inside the `backend` directory, execute:

```bash
uvicorn app.main:app --reload
```

The backend will run at:

```text
http://127.0.0.1:8000
```

---

## 9. API Documentation

FastAPI automatically generates interactive API documentation.

Once the server is running, access:

**Swagger UI**

```text
http://127.0.0.1:8000/docs
```

**ReDoc**

```text
http://127.0.0.1:8000/redoc
```

### Available API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend welcome message |
| GET | `/health` | Backend health check |
| GET | `/forecast/energy` | Energy demand forecasting |
| GET | `/anomalies/latest` | Latest anomaly detection |
| GET | `/climate/assets` | Climate-risk assessment |
| GET | `/optimisation/latest` | Energy optimisation recommendations |
| GET | `/analytics/summary` | Industrial energy analytics |
| GET | `/predictions/history` | Historical prediction records |

---

## 10. Database

ThermaSense AI uses SQLite for structured data storage.

The database maintains:

- Historical industrial sensor readings.
- Industrial asset information.
- Prediction logs.

Prediction results are stored to support historical monitoring and analysis.

The database is initialised through the backend application.

---

## 11. Machine Learning Approach

### Energy Demand Forecasting

**Algorithm:** XGBoost Regressor

Target variable:

`energy_consumption`

The model uses engineered industrial and environmental features to predict energy consumption.

### Anomaly Detection

**Algorithm:** Isolation Forest

The model identifies unusual operating patterns in industrial sensor readings.

### Climate Risk Assessment

The climate-risk module evaluates infrastructure vulnerabilities using available environmental and asset-level indicators.

### Energy Optimisation

The optimisation module combines efficiency indicators, threshold-based detection and rule-based recommendations to estimate potential operational improvements.

---

## 12. Testing

The backend includes automated API tests using Pytest and FastAPI TestClient.

Run:

```bash
pytest -v tests/test_api.py
```

The tests cover:

- API availability.
- Backend health.
- Energy forecasting.
- Anomaly detection.
- Climate-risk assessment.
- Energy optimisation.
- Analytics.
- Prediction history.

---

## 13. Prototype Scope and Limitations

ThermaSense AI is currently developed as a software-first prototype.

- Industrial sensor readings are simulated.
- Environmental datasets are used for climate-risk assessment.
- No physical industrial boiler or IoT hardware is required.
- Energy optimisation outputs are illustrative estimates rather than guaranteed savings.
- Climate-risk scores are prototype assessment outputs and should not be interpreted as certified engineering risk assessments.
- Model predictions depend on the quality and representativeness of the available datasets.

Further validation using real industrial measurements and engineering expertise would be required before operational deployment.

---

## 14. Future Enhancements

- Real-time IoT sensor integration using MQTT.
- Integration with industrial monitoring systems.
- Advanced predictive maintenance.
- More detailed climate projections and future scenario modelling.
- Improved asset-level geospatial risk visualisation.
- Automated energy optimisation.
- Production deployment and scalable database infrastructure.
- Enhanced interactive industrial dashboards.

---

## 15. Project Objective

The ultimate objective of ThermaSense AI is to provide an integrated industrial intelligence platform that supports:

- Energy-efficient industrial operations.
- Predictive equipment monitoring.
- Reduced operational costs.
- Improved carbon-emission tracking.
- Climate-resilient infrastructure planning.
- Data-driven industrial decision-making.

---

**ThermaSense AI – Making Industrial Operations Smarter, More Efficient and Climate Resilient.**
