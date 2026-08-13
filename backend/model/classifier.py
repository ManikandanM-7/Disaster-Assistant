import os
import re
import pickle
import random
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.preprocessing import LabelEncoder
from sklearn.pipeline import Pipeline

class DisasterClassifier:
    def __init__(self):
        """Initialize the disaster classifier components."""
        self.vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1,2), stop_words='english')
        self.model = None
        self.label_encoder = LabelEncoder()
        self.is_trained = False
        
    def preprocess_text(self, text: str) -> str:
        """
        Clean and preprocess text.
        
        Args:
            text: Raw input text
            
        Returns:
            Cleaned lowercase text
        """
        if not isinstance(text, str):
            return ""
        # Lowercase
        text = text.lower()
        # Remove special characters and digits
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        return text
        
    def train(self, csv_path: str) -> dict:
        """
        Train the classifier on the disaster dataset.
        
        Args:
            csv_path: Path to the training CSV data.
            
        Returns:
            Dictionary containing evaluation metrics.
        """
        print(f"Loading data from {csv_path}...")
        df = pd.read_csv(csv_path)
        
        # Ensure required columns are present
        if 'description' not in df.columns or 'disaster_type' not in df.columns:
            raise ValueError("Dataset must contain 'description' and 'disaster_type' columns")
            
        # Clean data
        df = df.dropna(subset=['description', 'disaster_type'])
        
        print("Preprocessing descriptions...")
        X = df['description'].apply(self.preprocess_text)
        y = self.label_encoder.fit_transform(df['disaster_type'])
        
        print("Splitting dataset...")
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        print("Training models...")
        # Try Random Forest
        rf_pipeline = Pipeline([
            ('tfidf', self.vectorizer),
            ('clf', RandomForestClassifier(n_estimators=100, random_state=42))
        ])
        
        # Try Naive Bayes
        nb_pipeline = Pipeline([
            ('tfidf', TfidfVectorizer(max_features=5000, ngram_range=(1,2), stop_words='english')),
            ('clf', MultinomialNB())
        ])
        
        rf_pipeline.fit(X_train, y_train)
        nb_pipeline.fit(X_train, y_train)
        
        rf_pred = rf_pipeline.predict(X_test)
        nb_pred = nb_pipeline.predict(X_test)
        
        rf_acc = accuracy_score(y_test, rf_pred)
        nb_acc = accuracy_score(y_test, nb_pred)
        
        print(f"Random Forest Accuracy: {rf_acc:.4f}")
        print(f"Naive Bayes Accuracy: {nb_acc:.4f}")
        
        # Pick the best model
        if rf_acc >= nb_acc:
            print("Selected Random Forest as the best model.")
            self.model = rf_pipeline
            best_pred = rf_pred
        else:
            print("Selected Naive Bayes as the best model.")
            self.model = nb_pipeline
            best_pred = nb_pred
            
        self.is_trained = True
        
        # Compute metrics
        metrics = {
            'accuracy': accuracy_score(y_test, best_pred),
            'classification_report': classification_report(
                y_test, best_pred, 
                target_names=self.label_encoder.classes_,
                output_dict=True
            ),
            'confusion_matrix': confusion_matrix(y_test, best_pred).tolist()
        }
        
        return metrics

    def _estimate_severity(self, text: str, disaster_type: str) -> int:
        """
        Estimate severity 1-5 based on keywords.
        
        Args:
            text: Input description.
            disaster_type: Predicted disaster type.
            
        Returns:
            Severity score from 1 to 5.
        """
        text = text.lower()
        
        severity_5_keywords = ['catastrophic', 'massive', 'devastated', 'uncontrollable', 'leveled']
        severity_4_keywords = ['severe', 'powerful', 'major', 'widespread', 'towering']
        severity_3_keywords = ['moderate', 'significant', 'heavy', 'damaging']
        severity_2_keywords = ['minor', 'slight', 'partial']
        
        for word in severity_5_keywords:
            if word in text:
                return 5
        for word in severity_4_keywords:
            if word in text:
                return 4
        for word in severity_3_keywords:
            if word in text:
                return 3
        for word in severity_2_keywords:
            if word in text:
                return 2
                
        # Default if no keywords match
        return random.randint(1, 3)
        
    def predict(self, description: str) -> dict:
        """
        Predict disaster type from description.
        
        Args:
            description: Text describing the disaster.
            
        Returns:
            Dictionary with prediction details.
        """
        if not self.is_trained:
            raise ValueError("Model is not trained yet. Call train() or load_model() first.")
            
        clean_text = self.preprocess_text(description)
        
        # Predict class and probabilities
        pred_idx = self.model.predict([clean_text])[0]
        probabilities = self.model.predict_proba([clean_text])[0]
        
        disaster_type = self.label_encoder.inverse_transform([pred_idx])[0]
        confidence = float(np.max(probabilities))
        severity = self._estimate_severity(description, disaster_type)
        
        # Map all probabilities to class names
        all_probs = {
            self.label_encoder.classes_[i]: float(prob)
            for i, prob in enumerate(probabilities)
        }
        
        return {
            'disaster_type': disaster_type,
            'confidence': confidence,
            'severity': severity,
            'all_probabilities': all_probs
        }
        
    def save_model(self, path: str):
        """
        Save trained model.
        
        Args:
            path: Path to save the model file.
        """
        if not self.is_trained:
            raise ValueError("Model is not trained. Nothing to save.")
            
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'wb') as f:
            pickle.dump({
                'model': self.model,
                'label_encoder': self.label_encoder
            }, f)
        print(f"Model saved to {path}")
            
    def load_model(self, path: str):
        """
        Load trained model.
        
        Args:
            path: Path to load the model from.
        """
        with open(path, 'rb') as f:
            data = pickle.load(f)
            self.model = data['model']
            self.label_encoder = data['label_encoder']
            self.is_trained = True
        print(f"Model loaded from {path}")
