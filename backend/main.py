import os
import sys
import logging

# Add backend dir to sys.path so relative imports work when running directly
sys.path.insert(0, os.path.dirname(__file__))

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from config import Config
from model.classifier import DisasterClassifier
from services.gemini_service import GeminiService
from services.analysis_service import AnalysisService


# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="DisasterGuard AI API",
    description="Intelligent Disaster Information Assistant API",
    version="2.0.0"
)

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
classifier = DisasterClassifier()
gemini_service = None
analysis_service = None

@app.on_event("startup")
def startup_event():
    global classifier, gemini_service, analysis_service
    
    # Load ML model
    model_path = Config.MODEL_PATH
    if os.path.exists(model_path):
        classifier.load_model(model_path)
        logger.info('ML model loaded successfully')
    else:
        logger.warning('No trained model found. Training new model...')
        dataset_path = Config.DATASET_PATH
        if not os.path.exists(dataset_path):
            logger.info('Generating dataset...')
            from backend.model.data_generator import generate_dataset
            generate_dataset(dataset_path)
        metrics = classifier.train(dataset_path)
        classifier.save_model(model_path)
        logger.info(f'Model trained with accuracy: {metrics.get("accuracy", "N/A")}')
    
    # Initialize Gemini service
    api_key = Config.GEMINI_API_KEY
    gemini_service = GeminiService(api_key=api_key if api_key else None)
    if gemini_service.is_configured():
        logger.info('Gemini AI service configured')
    else:
        logger.warning('Gemini API key not set. Using fallback recommendations.')
    
    # Initialize analysis service
    analysis_service = AnalysisService(
        dataset_path=Config.DATASET_PATH,
        charts_dir=Config.CHARTS_DIR
    )
    analysis_service.load_and_clean_data()


class ClassificationRequest(BaseModel):
    description: str
    location: str = ""

@app.post("/api/classify")
async def classify_emergency(req: ClassificationRequest):
    description = req.description.strip()
    if len(description) < 10:
        raise HTTPException(status_code=400, detail="Description must be at least 10 characters")
    
    try:
        result = classifier.predict(description)
        response = {
            'classification': result,
            'description': description,
            'evacuation_plan': ''
        }
        
        if gemini_service and gemini_service.is_configured():
            try:
                recommendations = gemini_service.generate_safety_recommendations(
                    disaster_type=result['disaster_type'],
                    severity=result['severity'],
                    description=description
                )
                evac_plan = gemini_service.generate_evacuation_plan(
                    disaster_type=result['disaster_type'],
                    location=req.location
                )
                response['recommendations'] = recommendations
                response['evacuation_plan'] = evac_plan
                response['gemini_available'] = True
            except Exception as e:
                logger.error(f'Gemini API error: {e}')
                response['recommendations'] = gemini_service._get_fallback_recommendations(result['disaster_type'])
                response['gemini_available'] = False
        else:
            if gemini_service:
                response['recommendations'] = gemini_service._get_fallback_recommendations(result['disaster_type'])
            response['gemini_available'] = False
            
        return response
    except Exception as e:
        logger.error(f'Classification error: {e}')
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/dashboard")
async def get_dashboard_data():
    if not analysis_service:
        raise HTTPException(status_code=503, detail="Analysis service not available")
    
    try:
        stats = analysis_service.get_summary_statistics()
        charts_data = analysis_service.get_interactive_charts_data()
        
        return {
            "stats": stats,
            "charts_data": charts_data
        }
    except Exception as e:
        logger.error(f'Dashboard error: {e}')
        raise HTTPException(status_code=500, detail=str(e))
