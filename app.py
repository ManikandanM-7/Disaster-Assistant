from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from config import Config
from model.classifier import DisasterClassifier
from services.gemini_service import GeminiService
from services.analysis_service import AnalysisService
import os
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.config.from_object(Config)

# Initialize services
classifier = DisasterClassifier()
gemini_service = None
analysis_service = None

def initialize_services():
    global classifier, gemini_service, analysis_service
    
    # Load ML model
    model_path = app.config['MODEL_PATH']
    if os.path.exists(model_path):
        classifier.load_model(model_path)
        logger.info('ML model loaded successfully')
    else:
        logger.warning('No trained model found. Training new model...')
        dataset_path = app.config['DATASET_PATH']
        if not os.path.exists(dataset_path):
            logger.info('Generating dataset...')
            from model.data_generator import generate_dataset
            generate_dataset(dataset_path)
        metrics = classifier.train(dataset_path)
        classifier.save_model(model_path)
        logger.info(f'Model trained with accuracy: {metrics.get("accuracy", "N/A")}')
    
    # Initialize Gemini service
    api_key = app.config['GEMINI_API_KEY']
    gemini_service = GeminiService(api_key=api_key if api_key else None)
    if gemini_service.is_configured():
        logger.info('Gemini AI service configured')
    else:
        logger.warning('Gemini API key not set. Using fallback recommendations.')
    
    # Initialize analysis service
    analysis_service = AnalysisService(
        dataset_path=app.config['DATASET_PATH'],
        charts_dir=app.config['CHARTS_DIR']
    )

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/classify', methods=['POST'])
def classify():
    description = request.form.get('description', '').strip()
    
    if not description or len(description) < 10:
        flash('Please provide a detailed description of the emergency situation (at least 10 characters).', 'error')
        return redirect(url_for('index'))
    
    try:
        # Classify the disaster
        result = classifier.predict(description)
        
        # Generate AI recommendations
        recommendations = {}
        evacuation_plan = ''
        gemini_available = False
        
        if gemini_service:
            if gemini_service.is_configured():
                try:
                    recommendations = gemini_service.generate_safety_recommendations(
                        disaster_type=result['disaster_type'],
                        severity=result['severity'],
                        description=description
                    )
                    evacuation_plan = gemini_service.generate_evacuation_plan(
                        disaster_type=result['disaster_type'],
                        location=request.form.get('location', '')
                    )
                    gemini_available = True
                except Exception as e:
                    logger.error(f'Gemini API error: {e}')
                    recommendations = gemini_service._get_fallback_recommendations(result['disaster_type'])
            else:
                recommendations = gemini_service._get_fallback_recommendations(result['disaster_type'])
        
        return render_template('result.html',
            result=result,
            description=description,
            recommendations=recommendations,
            evacuation_plan=evacuation_plan,
            gemini_available=gemini_available
        )
    except Exception as e:
        logger.error(f'Classification error: {e}')
        flash(f'An error occurred during analysis. Please try again.', 'error')
        return redirect(url_for('index'))

@app.route('/dashboard')
def dashboard():
    try:
        if analysis_service:
            cleaning_summary = analysis_service.load_and_clean_data()
            stats = analysis_service.get_summary_statistics()
            charts = analysis_service.generate_all_charts()
            
            return render_template('dashboard.html',
                stats=stats,
                charts=charts,
                cleaning_summary=cleaning_summary
            )
        else:
            flash('Analysis service not available.', 'error')
            return redirect(url_for('index'))
    except Exception as e:
        logger.error(f'Dashboard error: {e}')
        flash(f'Error loading dashboard: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/api/classify', methods=['POST'])
def api_classify():
    """REST API endpoint for programmatic access."""
    data = request.get_json()
    if not data or 'description' not in data:
        return jsonify({'error': 'Missing description field'}), 400
    
    description = data['description'].strip()
    if len(description) < 10:
        return jsonify({'error': 'Description must be at least 10 characters'}), 400
    
    try:
        result = classifier.predict(description)
        response = {
            'classification': result,
            'description': description
        }
        
        if gemini_service and gemini_service.is_configured():
            try:
                recommendations = gemini_service.generate_safety_recommendations(
                    disaster_type=result['disaster_type'],
                    severity=result['severity'],
                    description=description
                )
                response['recommendations'] = recommendations
                response['gemini_available'] = True
            except:
                response['recommendations'] = gemini_service._get_fallback_recommendations(result['disaster_type'])
                response['gemini_available'] = False
        else:
            if gemini_service:
                response['recommendations'] = gemini_service._get_fallback_recommendations(result['disaster_type'])
            response['gemini_available'] = False
        
        return jsonify(response)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Initialize on startup
with app.app_context():
    initialize_services()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
