#!/usr/bin/env python3
"""
Train Machine Learning model for car fault prediction
"""

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

def generate_training_data():
    """Generate synthetic training data"""
    np.random.seed(42)
    
    # Define symptoms
    symptoms = [
        'no_lights', 'dim_lights', 'no_crank', 'click_sound',
        'battery_warning', 'slow_crank', 'cranks_no_start',
        'misfires', 'rough_idle', 'hissing_sound', 
        'overheating', 'steam_from_hood'
    ]
    
    # Define fault patterns
    fault_patterns = {
        'dead_battery': [1,0,1,1,0,0,0,0,0,0,0,0],
        'bad_alternator': [0,1,0,0,1,1,0,0,0,0,0,0],
        'bad_starter': [0,0,1,1,0,0,0,0,0,0,0,0],
        'no_fuel': [0,0,0,0,0,0,1,0,0,0,0,0],
        'spark_plugs_failed': [0,0,0,0,0,0,0,1,1,0,0,0],
        'vacuum_leak': [0,0,0,0,0,0,0,0,1,1,0,0],
        'overheating': [0,0,0,0,0,0,0,0,0,0,1,1]
    }
    
    X = []
    y = []
    
    for fault, pattern in fault_patterns.items():
        for _ in range(200):  # 200 samples per fault
            # Add noise (real-world variation)
            noisy_pattern = []
            for p in pattern:
                if p == 1:
                    noisy_pattern.append(1 if np.random.random() < 0.85 else 0)
                else:
                    noisy_pattern.append(1 if np.random.random() < 0.10 else 0)
            X.append(noisy_pattern)
            y.append(fault)
    
    return pd.DataFrame(X, columns=symptoms), pd.Series(y)

def main():
    print("🚗 Training Car Fault Prediction Model...")
    
    # Generate data
    X, y = generate_training_data()
    print(f"📊 Dataset size: {len(X)} samples, {len(X.columns)} features")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Train model
    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        random_state=42
    )
    
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"✅ Model trained!")
    print(f"🎯 Accuracy: {accuracy:.2%}")
    print("\n📋 Classification Report:")
    print(classification_report(y_test, y_pred))
    
    # Save model
    os.makedirs('models', exist_ok=True)
    joblib.dump(model, 'models/car_fault_model.pkl')
    print("💾 Model saved to models/car_fault_model.pkl")
    
    # Feature importance
    importance = pd.DataFrame({
        'feature': X.columns,
        'importance': model.feature_importances_
    }).sort_values('importance', ascending=False)
    
    print("\n🔍 Top 5 Most Important Symptoms:")
    print(importance.head())
    
    return model

if __name__ == "__main__":
    main()
