from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import json
import os
from sentiment_engine import SentimentAnalyzer

app = Flask(__name__)
CORS(app)  # Enable cross-origin requests from React frontend

# Initialize sentiment analyzer
analyzer = SentimentAnalyzer()

# Store analysis history (in production, use a database)
HISTORY_FILE = 'analysis_history.json'

def load_history():
    """Load analysis history from file"""
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, 'r') as f:
            return json.load(f)
    return []

def save_history(history):
    """Save analysis history to file"""
    with open(HISTORY_FILE, 'w') as f:
        json.dump(history, f, indent=2)

@app.route('/api/analyze', methods=['POST'])
def analyze_text():
    """
    Endpoint to analyze sentiment of provided text
    Expected JSON: {"text": "Your text here"}
    """
    try:
        data = request.get_json()
        text = data.get('text', '').strip()
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        # Perform sentiment analysis
        result = analyzer.analyze(text)
        
        # Add timestamp and save to history
        result['timestamp'] = datetime.now().isoformat()
        result['text_preview'] = text[:100] + ('...' if len(text) > 100 else '')
        
        history = load_history()
        history.append(result)
        
        # Keep only last 100 entries
        if len(history) > 100:
            history = history[-100:]
        
        save_history(history)
        
        return jsonify(result), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    """
    Endpoint to retrieve analysis history
    Returns: List of past analyses with timestamps
    """
    try:
        history = load_history()
        return jsonify(history), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/statistics', methods=['GET'])
def get_statistics():
    """
    Endpoint to get aggregate statistics
    Returns: Overall sentiment distribution and trends
    """
    try:
        history = load_history()
        
        if not history:
            return jsonify({
                'total_analyses': 0,
                'sentiment_distribution': {},
                'average_scores': {}
            }), 200
        
        # Calculate statistics
        total = len(history)
        positive = sum(1 for h in history if h['sentiment'] == 'positive')
        negative = sum(1 for h in history if h['sentiment'] == 'negative')
        neutral = sum(1 for h in history if h['sentiment'] == 'neutral')
        
        avg_polarity = sum(h['polarity'] for h in history) / total
        avg_subjectivity = sum(h['subjectivity'] for h in history) / total
        
        stats = {
            'total_analyses': total,
            'sentiment_distribution': {
                'positive': positive,
                'negative': negative,
                'neutral': neutral
            },
            'average_scores': {
                'polarity': round(avg_polarity, 3),
                'subjectivity': round(avg_subjectivity, 3)
            }
        }
        
        return jsonify(stats), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/clear-history', methods=['DELETE'])
def clear_history():
    """Clear all analysis history"""
    try:
        save_history([])
        return jsonify({'message': 'History cleared successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'Sentiment Analysis API'}), 200

if __name__ == '__main__':
    print("🚀 Starting Sentiment Analysis Server...")
    print("📊 Server running on http://localhost:5000")
    print("🔗 Make sure your React frontend is running on http://localhost:3000")
    app.run(debug=True, host='0.0.0.0', port=5000)