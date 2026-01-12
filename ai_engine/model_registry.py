"""
Model Registry Module
Manages ML model loading, registration, and retrieval using pickle
"""

import pickle
import os
from typing import Dict, Any, Optional
from pathlib import Path


class ModelRegistry:
    """
    Enterprise Model Registry
    Dynamically loads and manages ML models from pickle files
    """
    
    def __init__(self, models_dir: str = "models"):
        """
        Initialize the model registry
        
        Args:
            models_dir: Directory containing pickle model files
        """
        # Use absolute path relative to this file's location
        if not Path(models_dir).is_absolute():
            self.models_dir = Path(__file__).parent / models_dir
        else:
            self.models_dir = Path(models_dir)
        self.models: Dict[str, Any] = {}
        self.model_metadata: Dict[str, Dict] = {}
        
    def load_model(self, model_name: str) -> bool:
        """
        Load a model from pickle file
        
        Args:
            model_name: Name of the model (without .pkl extension)
            
        Returns:
            True if model loaded successfully, False otherwise
        """
        try:
            model_path = self.models_dir / f"{model_name}.pkl"
            
            if not model_path.exists():
                print(f"Warning: Model file {model_path} not found. Creating dummy model.")
                # Create a dummy model for demonstration
                self.models[model_name] = self._create_dummy_model(model_name)
                self.model_metadata[model_name] = {
                    "status": "dummy",
                    "type": model_name.split("_")[0],
                    "loaded": True
                }
                return True
            
            with open(model_path, 'rb') as f:
                self.models[model_name] = pickle.load(f)
            
            self.model_metadata[model_name] = {
                "status": "loaded",
                "type": model_name.split("_")[0],
                "loaded": True
            }
            
            print(f"✓ Model '{model_name}' loaded successfully")
            return True
            
        except Exception as e:
            print(f"✗ Error loading model '{model_name}': {str(e)}")
            # Create dummy model as fallback
            self.models[model_name] = self._create_dummy_model(model_name)
            self.model_metadata[model_name] = {
                "status": "dummy",
                "type": model_name.split("_")[0],
                "loaded": False,
                "error": str(e)
            }
            return False
    
    def _create_dummy_model(self, model_name: str) -> Any:
        """
        Create a dummy model for demonstration purposes
        In production, this would be replaced with actual model loading
        """
        class DummyModel:
            def __init__(self, name):
                self.name = name
                
            def predict(self, data):
                """Dummy prediction logic"""
                if "fake_news" in name:
                    # Simulate fake news detection
                    return [0.75] if "fake" in str(data).lower() else [0.25]
                elif "sentiment" in name:
                    # Simulate sentiment analysis
                    positive_words = ["good", "great", "excellent", "happy", "love"]
                    text = str(data).lower()
                    score = sum(1 for word in positive_words if word in text) / len(positive_words) if positive_words else 0.5
                    return [score]
                elif "fraud" in name:
                    # Simulate fraud detection
                    amount = float(data.get("amount", 0)) if isinstance(data, dict) else 0
                    return [0.9] if amount > 10000 else [0.3]
                return [0.5]
                
            def predict_proba(self, data):
                """Dummy probability prediction"""
                pred = self.predict(data)
                return [[1 - pred[0], pred[0]]]
        
        return DummyModel(model_name)
    
    def get_model(self, model_name: str) -> Optional[Any]:
        """
        Retrieve a loaded model
        
        Args:
            model_name: Name of the model
            
        Returns:
            Model object or None if not found
        """
        if model_name not in self.models:
            # Try to load if not already loaded
            self.load_model(model_name)
        
        return self.models.get(model_name)
    
    def register_model(self, model_name: str, model: Any, metadata: Dict = None):
        """
        Manually register a model
        
        Args:
            model_name: Name of the model
            model: Model object
            metadata: Optional metadata dictionary
        """
        self.models[model_name] = model
        self.model_metadata[model_name] = metadata or {"status": "registered"}
    
    def list_models(self) -> Dict[str, Dict]:
        """
        List all registered models with their metadata
        
        Returns:
            Dictionary of model names and their metadata
        """
        return self.model_metadata.copy()
    
    def is_model_loaded(self, model_name: str) -> bool:
        """
        Check if a model is loaded
        
        Args:
            model_name: Name of the model
            
        Returns:
            True if model is loaded, False otherwise
        """
        return model_name in self.models and self.models[model_name] is not None
    
    def load_all_models(self, model_names: list):
        """
        Load multiple models at once
        
        Args:
            model_names: List of model names to load
        """
        for model_name in model_names:
            self.load_model(model_name)


# Global model registry instance
model_registry = ModelRegistry(models_dir="models")

