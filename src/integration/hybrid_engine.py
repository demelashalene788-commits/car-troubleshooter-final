#!/usr/bin/env python3
"""
Hybrid Engine combining Prolog Expert System with Machine Learning
"""

from pyswip import Prolog
import joblib
import os
import sys

class HybridCarTroubleshooter:
    def __init__(self):
        print("="*50)
        print("🔧 Initializing Hybrid Car Troubleshooter")
        print("="*50)
        
        # Initialize Prolog
        self.prolog = Prolog()
        prolog_path = os.path.join('src', 'knowledge_base', 'car_kb.pl')
        self.prolog.consult(prolog_path)
        print("✅ Prolog Expert System loaded")
        
        # Load ML model
        model_path = os.path.join('models', 'car_fault_model.pkl')
        if os.path.exists(model_path):
            self.ml_model = joblib.load(model_path)
            print("✅ ML Model loaded")
        else:
            print("⚠️ ML Model not found. Run python3 src/ml_model/train_model.py first")
            self.ml_model = None
        
        self.symptoms = []
        print("✅ System ready!\n")
    
    def add_symptom(self, symptom):
        """Add a symptom to the system"""
        self.symptoms.append(symptom)
        self.prolog.assertz(f"symptom_observed({symptom})")
        print(f"   ✓ Added: {symptom}")
    
    def ml_predict(self):
        """Predict using Machine Learning"""
        if self.ml_model is None:
            return None
        
        # Create feature vector (12 symptoms in specific order)
        feature_order = [
            'no_lights', 'dim_lights', 'no_crank', 'click_sound',
            'battery_warning', 'slow_crank', 'cranks_no_start',
            'misfires', 'rough_idle', 'hissing_sound', 
            'overheating', 'steam_from_hood'
        ]
        
        vector = [1 if s in self.symptoms else 0 for s in feature_order]
        
        # Predict
        prediction = self.ml_model.predict([vector])[0]
        probabilities = self.ml_model.predict_proba([vector])[0]
        confidence = max(probabilities) * 100
        
        return {'fault': prediction, 'confidence': confidence}
    
    def prolog_diagnose(self):
        """Diagnose using Prolog Expert System"""
        try:
            # Query Prolog for diagnosis
            query = "diagnose(Fault, Confidence)"
            results = list(self.prolog.query(query))
            
            if results:
                return {
                    'fault': results[0]['Fault'],
                    'confidence': results[0]['Confidence']
                }
            else:
                return None
        except Exception as e:
            print(f"Prolog error: {e}")
            return None
    
    def hybrid_diagnose(self, mode='ensemble'):
        """
        Hybrid diagnosis combining both systems
        modes: 'ml', 'expert', 'ensemble', 'weighted'
        """
        print("\n" + "="*50)
        print("🔍 RUNNING HYBRID DIAGNOSIS")
        print("="*50)
        print(f"📋 Symptoms: {', '.join(self.symptoms) if self.symptoms else 'None'}")
        print(f"🎯 Mode: {mode.upper()}")
        print("-"*50)
        
        # Get predictions
        ml_result = self.ml_predict() if self.ml_model else None
        prolog_result = self.prolog_diagnose()
        
        if mode == 'ml' and ml_result:
            result = ml_result
            result['method'] = 'Machine Learning'
            
        elif mode == 'expert' and prolog_result:
            result = prolog_result
            result['method'] = 'Expert System (Prolog)'
            
        elif mode == 'ensemble':
            # Use ML if confidence > 80%, otherwise use Prolog
            if ml_result and ml_result['confidence'] > 80:
                result = ml_result
                result['method'] = 'ML (High Confidence)'
            elif prolog_result:
                result = prolog_result
                result['method'] = 'Expert System (Default)'
            else:
                result = None
                
        elif mode == 'weighted':
            # Weighted average (40% ML, 60% Prolog)
            if ml_result and prolog_result:
                avg_confidence = (ml_result['confidence'] * 0.4 + prolog_result['confidence'] * 0.6)
                # Use Prolog's fault (more reliable)
                result = {
                    'fault': prolog_result['fault'],
                    'confidence': avg_confidence,
                    'method': 'Weighted (40% ML + 60% Expert)'
                }
            elif ml_result:
                result = ml_result
                result['method'] = 'ML Only'
            elif prolog_result:
                result = prolog_result
                result['method'] = 'Expert Only'
            else:
                result = None
        else:
            result = prolog_result or ml_result
            if result:
                result['method'] = 'Fallback'
        
        # Display results
        if result:
            print(f"\n🎯 DIAGNOSIS: {result['fault'].replace('_', ' ').upper()}")
            print(f"📊 CONFIDENCE: {result['confidence']:.1f}%")
            print(f"🧠 METHOD: {result['method']}")
        else:
            print("\n❌ No diagnosis possible. Please add more symptoms.")
        
        print("="*50)
        return result
    
    def reset(self):
        """Reset the system"""
        self.symptoms = []
        self.prolog.retractall("symptom_observed(_)")
        print("🔄 System reset. All symptoms cleared.")
    
    def interactive_mode(self):
        """Interactive mode for user input"""
        print("\n" + "="*50)
        print("🎮 INTERACTIVE MODE")
        print("="*50)
        print("Enter symptoms one by one. Type 'done' to finish.")
        print("Available symptoms: no_lights, dim_lights, no_crank, click_sound,")
        print("battery_warning, slow_crank, cranks_no_start, misfires,")
        print("rough_idle, hissing_sound, overheating, steam_from_hood")
        print("-"*50)
        
        while True:
            symptom = input("Symptom: ").strip().lower()
            if symptom == 'done':
                break
            if symptom:
                self.add_symptom(symptom)
        
        return self.hybrid_diagnose(mode='weighted')

def main():
    """Main function to run the hybrid system"""
    troubleshooter = HybridCarTroubleshooter()
    
    # Demo with sample symptoms
    print("Running demo with sample symptoms...")
    troubleshooter.add_symptom('no_lights')
    troubleshooter.add_symptom('no_crank')
    troubleshooter.add_symptom('click_sound')
    
    # Run hybrid diagnosis
    result = troubleshooter.hybrid_diagnose(mode='weighted')
    
    print("\n" + "="*50)
    print("💡 RECOMMENDED ACTIONS:")
    print("="*50)
    if result and result['fault'] == 'dead_battery':
        print("1. Check battery terminals for corrosion")
        print("2. Test battery voltage (should be 12.6V)")
        print("3. Try jump starting the car")
        print("4. Replace battery if >3 years old")

if __name__ == "__main__":
    main()
