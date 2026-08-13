# Intelligent Disaster Information Assistant (DisasterGuard AI)

![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![Flask](https://img.shields.io/badge/flask-3.1.1-green.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.6.1-orange.svg)
![Gemini](https://img.shields.io/badge/Gemini-AI-purple.svg)

## Description
Intelligent Disaster Information Assistant (DisasterGuard AI) is a Flask-based web application that leverages machine learning and Google's Gemini AI to classify emergency situations, provide actionable safety recommendations, and generate evacuation plans dynamically.

## Features
- **Disaster Classification:** Uses machine learning to categorize disaster descriptions and determine severity.
- **AI-Powered Recommendations:** Integrates with Gemini AI to generate custom, context-aware safety recommendations.
- **Dynamic Evacuation Plans:** Leverages generative AI to suggest localized evacuation strategies.
- **Analytics Dashboard:** Provides a statistical overview and visualizations of disaster data.
- **RESTful API:** Offers an endpoint for programmatic access to the classification and recommendation engine.

## Tech Stack
- **Backend Framework:** Flask
- **Machine Learning:** scikit-learn, pandas, numpy
- **Generative AI:** google-generativeai
- **Data Visualization:** matplotlib, seaborn

## Setup Instructions

1. **Clone the repository** (or download the source code):
   ```bash
   git clone <repository-url>
   cd disaster-assistant
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Linux/macOS:
   source venv/bin/activate
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set the Gemini API Key:**
   Set the `GEMINI_API_KEY` environment variable in your terminal.
   ```bash
   # On Windows (Command Prompt):
   set GEMINI_API_KEY=your_api_key_here
   # On Windows (PowerShell):
   $env:GEMINI_API_KEY="your_api_key_here"
   # On Linux/macOS:
   export GEMINI_API_KEY=your_api_key_here
   ```

5. **Run the Application:**
   ```bash
   python app.py
   ```
   The application will be available at `http://127.0.0.1:5000/`.

## Usage Guide
- **Home:** Submit descriptions of emergency situations to receive classifications and AI-generated advice.
- **Dashboard:** View data analytics and visualizations from the underlying dataset.
- **About:** Learn more about the project and its goals.

## API Documentation

### Classify Disaster
**Endpoint:** `POST /api/classify`

**Request Headers:**
- `Content-Type: application/json`

**Request Body:**
```json
{
  "description": "Heavy rainfall and rising water levels near the river banks..."
}
```

**Response (200 OK):**
```json
{
  "classification": {
    "disaster_type": "Flood",
    "severity": "High"
  },
  "description": "Heavy rainfall and rising water levels near the river banks...",
  "gemini_available": true,
  "recommendations": {
    "immediate_actions": [...],
    "safety_precautions": [...]
  }
}
```

## Project Structure
```
disaster-assistant/
│
├── app.py                  # Main Flask application
├── config.py               # Configuration settings
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
├── model/                  # Machine learning models and data generators
│   ├── __init__.py
│   ├── classifier.py
│   └── data_generator.py
├── services/               # Integration services
│   ├── analysis_service.py
│   └── gemini_service.py
├── data/                   # Datasets
├── static/                 # Static assets (css, js, charts)
│   └── charts/
└── templates/              # HTML templates (index, result, dashboard, about)
```

## Academic Context
Developed as part of the AGI1401 curriculum, integrating concepts from AL1 and AL2 for practical application of machine learning, backend web development, and generative AI.

## Screenshots
*(Placeholders for future screenshots)*
- **Home Screen:** UI for entering disaster descriptions.
- **Results Page:** AI recommendations and classification.
- **Dashboard:** Analytics and graphs.

## License
MIT License. See `LICENSE` for more information.
