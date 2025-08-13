#!/usr/bin/env python3
"""
Teste básico da migração do AnomalyDetector
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_basic_import():
    """Test if basic import works"""
    try:
        from models.anomaly_detection import AnomalyDetector
        print("✅ Import AnomalyDetector OK")
        
        # Test instantiation
        detector = AnomalyDetector()
        print(f"✅ AnomalyDetector criado: {detector.model_name}")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro no import: {e}")
        return False

if __name__ == "__main__":
    success = test_basic_import()
    if success:
        print("🎉 Migração básica funcionando!")
    else:
        print("💥 Problemas na migração")
        sys.exit(1)