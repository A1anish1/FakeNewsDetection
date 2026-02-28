import os
import pickle

def save_model(model, path='models/fake_news_model.pkl'):
    """Save trained model to disk"""
    os.makedirs('models', exist_ok=True)
    with open(path, 'wb') as f:
        pickle.dump(model, f)

def load_model(path='models/fake_news_model.pkl'):
    """Load saved model from disk"""
    if os.path.exists(path):
        with open(path, 'rb') as f:
            return pickle.load(f)
    return None