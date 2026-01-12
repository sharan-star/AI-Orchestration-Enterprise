"""
Data Preprocessing Module
Handles data cleaning, transformation, and preparation for ML models
"""

import re
from typing import Dict, Any, List, Union


class DataPreprocessor:
    """
    Enterprise Data Preprocessing Engine
    Handles various data transformation tasks
    """
    
    @staticmethod
    def preprocess_text(text: str) -> str:
        """
        Preprocess text data for NLP models
        
        Args:
            text: Raw text input
            
        Returns:
            Cleaned and normalized text
        """
        if not isinstance(text, str):
            text = str(text)
        
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters but keep spaces
        text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    @staticmethod
    def preprocess_news_article(data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Preprocess news article data
        
        Args:
            data: Raw article data dictionary
            
        Returns:
            Preprocessed article data
        """
        processed = {}
        
        # Extract and clean title
        if 'title' in data:
            processed['title'] = DataPreprocessor.preprocess_text(data['title'])
        
        # Extract and clean content
        if 'content' in data:
            processed['content'] = DataPreprocessor.preprocess_text(data['content'])
        elif 'text' in data:
            processed['content'] = DataPreprocessor.preprocess_text(data['text'])
        
        # Extract metadata
        processed['source'] = data.get('source', 'unknown')
        processed['author'] = data.get('author', 'unknown')
        processed['date'] = data.get('date', 'unknown')
        
        # Combine title and content for analysis
        processed['full_text'] = f"{processed.get('title', '')} {processed.get('content', '')}"
        
        return processed
    
    @staticmethod
    def preprocess_payment_data(data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Preprocess payment/transaction data
        
        Args:
            data: Raw payment data dictionary
            
        Returns:
            Preprocessed payment data
        """
        processed = {}
        
        # Extract amount
        amount = data.get('amount', 0)
        try:
            processed['amount'] = float(amount)
        except (ValueError, TypeError):
            processed['amount'] = 0.0
        
        # Extract user information
        processed['user_id'] = data.get('user_id', 'unknown')
        processed['merchant'] = data.get('merchant', 'unknown')
        
        # Extract location data
        processed['location'] = data.get('location', 'unknown')
        processed['ip_address'] = data.get('ip_address', 'unknown')
        
        # Extract timestamp
        processed['timestamp'] = data.get('timestamp', 'unknown')
        
        # Calculate features
        processed['is_high_value'] = processed['amount'] > 1000
        processed['is_foreign'] = processed.get('location', '').lower() != 'domestic'
        
        return processed
    
    @staticmethod
    def preprocess_sentiment_data(data: Union[str, Dict[str, Any]]) -> str:
        """
        Preprocess data for sentiment analysis
        
        Args:
            data: Text string or dictionary with text field
            
        Returns:
            Preprocessed text string
        """
        if isinstance(data, dict):
            text = data.get('text', data.get('content', data.get('title', '')))
        else:
            text = str(data)
        
        return DataPreprocessor.preprocess_text(text)
    
    @staticmethod
    def preprocess_for_model(model_name: str, data: Any) -> Any:
        """
        Route preprocessing based on model type
        
        Args:
            model_name: Name of the model
            data: Raw input data
            
        Returns:
            Preprocessed data appropriate for the model
        """
        if 'fake_news' in model_name:
            if isinstance(data, dict):
                return DataPreprocessor.preprocess_news_article(data)
            else:
                return {'content': DataPreprocessor.preprocess_text(str(data))}
        
        elif 'sentiment' in model_name:
            return DataPreprocessor.preprocess_sentiment_data(data)
        
        elif 'fraud' in model_name:
            if isinstance(data, dict):
                return DataPreprocessor.preprocess_payment_data(data)
            else:
                return {'amount': float(data) if isinstance(data, (int, float)) else 0}
        
        # Default: return as-is
        return data

