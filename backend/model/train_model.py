import os
import sys

# Ensure the parent directory is in the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from model.data_generator import generate_disaster_data
from model.classifier import DisasterClassifier

def main():
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(root_dir, 'data')
    model_dir = os.path.join(root_dir, 'model')
    
    csv_path = os.path.join(data_dir, 'disaster_dataset.csv')
    model_path = os.path.join(model_dir, 'disaster_model.pkl')
    
    # 1. Check if dataset exists, if not run data_generator
    if not os.path.exists(csv_path):
        print("Dataset not found. Generating data...")
        os.makedirs(data_dir, exist_ok=True)
        df = generate_disaster_data(600)
        df.to_csv(csv_path, index=False)
        print(f"Generated dataset and saved to {csv_path}")
    else:
        print(f"Dataset found at {csv_path}")
        
    # 2. Create DisasterClassifier instance
    classifier = DisasterClassifier()
    
    # 3. Train on the dataset
    print("\n--- Training Model ---")
    metrics = classifier.train(csv_path)
    
    # 4. Print detailed metrics
    print("\n--- Model Metrics ---")
    print(f"Accuracy: {metrics['accuracy']:.4f}")
    
    print("\nClassification Report:")
    report = metrics['classification_report']
    
    # Print per-class metrics
    for label, scores in report.items():
        if isinstance(scores, dict):
            print(f"Class: {label}")
            print(f"  Precision: {scores.get('precision', 0):.4f}")
            print(f"  Recall:    {scores.get('recall', 0):.4f}")
            print(f"  F1-Score:  {scores.get('f1-score', 0):.4f}")
            print(f"  Support:   {scores.get('support', 0)}")
    
    # 5. Save model
    print("\n--- Saving Model ---")
    classifier.save_model(model_path)
    
    # 6. Test with 5 sample predictions
    print("\n--- Sample Predictions ---")
    samples = [
        "A catastrophic 7.8 magnitude earthquake devastated the city, leaving buildings leveled.",
        "Heavy monsoon rains triggered severe flash floods across the coastal town.",
        "A minor chemical leak at the industrial plant caused slight panic but was contained quickly.",
        "Uncontrollable forest fires spread across the national park, threatening nearby homes.",
        "Prolonged dry spell and massive water scarcity severely impacted agriculture."
    ]
    
    for i, text in enumerate(samples, 1):
        print(f"\nSample {i}: '{text}'")
        result = classifier.predict(text)
        print(f"  Predicted Type: {result['disaster_type']}")
        print(f"  Confidence:     {result['confidence']:.4f}")
        print(f"  Est. Severity:  {result['severity_estimate']}/5")

if __name__ == "__main__":
    main()
