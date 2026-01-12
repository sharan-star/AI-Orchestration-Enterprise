# ML Models Directory

This directory contains the machine learning model files in pickle format.

## Model Files

The following models are expected:

1. **fake_news_model.pkl** - Fake news detection model
2. **sentiment_model.pkl** - Sentiment analysis model
3. **fraud_model.pkl** - Fraud detection model

## Note

Currently, the system uses dummy models for demonstration purposes. The model registry will create dummy models automatically if the pickle files are not found.

## For Production

To use actual trained models:

1. Train your models using scikit-learn
2. Save them using pickle:
   ```python
   import pickle
   with open('fake_news_model.pkl', 'wb') as f:
       pickle.dump(trained_model, f)
   ```
3. Place the .pkl files in this directory
4. The model registry will automatically load them

## Model Interface

Models should implement:
- `predict(data)` - Returns prediction array
- `predict_proba(data)` - Returns probability array (optional)

