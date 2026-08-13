# DisasterGuard AI

> An enterprise-grade, full-stack AI application for intelligent disaster classification and safety recommendations. Built with **FastAPI** + **React** + **Google Gemini**.

[![FastAPI](https://img.shields.io/badge/FastAPI-0.141-009688?style=flat&logo=fastapi)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-18-61DAFB?style=flat&logo=react)](https://reactjs.org)
[![Vite](https://img.shields.io/badge/Vite-5-646CFF?style=flat&logo=vite)](https://vitejs.dev)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat&logo=python)](https://python.org)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind-3-38B2AC?style=flat&logo=tailwind-css)](https://tailwindcss.com)

---

## Architecture

```
disaster-assistant/
├── backend/                        # Python / FastAPI backend
│   ├── main.py                     # FastAPI app, CORS, OpenAPI docs
│   ├── config.py                   # Environment configuration
│   ├── model/
│   │   ├── classifier.py           # TF-IDF + Random Forest NLP pipeline
│   │   ├── data_generator.py       # Synthetic disaster dataset generator
│   │   ├── train_model.py          # Training + evaluation script
│   │   └── disaster_model.pkl      # Serialized trained model
│   ├── services/
│   │   ├── gemini_service.py       # Google Gemini AI integration
│   │   └── analysis_service.py     # Pandas analytics → JSON aggregates
│   └── data/
│       └── disaster_dataset.csv    # 600+ record synthetic dataset
│
└── frontend/                       # React + Vite + TypeScript frontend
    ├── src/
    │   ├── lib/api.ts              # Typed Axios API client
    │   ├── components/
    │   │   └── Navbar.tsx          # Sticky nav with React Router
    │   └── pages/
    │       ├── Home.tsx            # Classification form + result panel
    │       ├── Dashboard.tsx       # Recharts analytics dashboard
    │       └── About.tsx           # Tech stack + academic context
    ├── tailwind.config.js          # Custom design tokens
    └── vite.config.ts              # Dev proxy → FastAPI
```

## Tech Stack

| Layer | Technology |
|---|---|
| Backend API | FastAPI, Uvicorn, Pydantic v2 |
| Machine Learning | Scikit-learn, TF-IDF, Random Forest |
| Generative AI | Google Gemini 2.0 Flash |
| Data Analytics | Pandas, NumPy (JSON aggregates) |
| Frontend | React 18, TypeScript, Vite |
| UI & Styling | Tailwind CSS v3, Lucide React |
| Charts | Recharts (interactive, hoverable) |

## Running Locally

### 1. Backend (FastAPI)

```bash
cd backend
# Activate virtual environment
..\venv\Scripts\activate      # Windows

# Start the server
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Backend runs at: **http://localhost:8000**
Swagger API docs: **http://localhost:8000/docs**

### 2. Set your Gemini API Key

Create `backend/.env`:
```
GEMINI_API_KEY=your_key_here
```

### 3. Frontend (React)

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at: **http://localhost:5173**

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/classify` | Classify emergency + get AI recommendations |
| `GET` | `/api/dashboard` | Fetch analytics stats + chart JSON data |
| `GET` | `/docs` | Interactive Swagger UI |
| `GET` | `/redoc` | ReDoc API documentation |

### Example Request
```bash
curl -X POST http://localhost:8000/api/classify \
  -H "Content-Type: application/json" \
  -d '{"description": "A 6.5 magnitude earthquake struck the coastal region", "location": "Chennai"}'
```

---

## Academic Context

- **Department**: Artificial Intelligence & Data Science
- **Course**: AGI1401 — AI & Advanced Programming
- **Year / Sem**: IV / VII | **Batch**: 2023-2027
- **Institution**: M. Kumarasamy College of Engineering
