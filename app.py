from flask import Flask, render_template, request, jsonify
from sentiment_analyzer import SentimentAnalyzer
import json

app = Flask(__name__)
analyzer = SentimentAnalyzer()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze_sentiment():
    try:
        data = request.get_json()
        text = data.get('text', '')
        
        if not text.strip():
            return jsonify({'error': 'Please provide some text to analyze'}), 400
        
        # Perform sentiment analysis
        result = analyzer.comprehensive_analysis(text)
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/batch_analyze', methods=['POST'])
def batch_analyze():
    try:
        data = request.get_json()
        texts = data.get('texts', [])
        
        if not texts:
            return jsonify({'error': 'Please provide texts to analyze'}), 400
        
        results = []
        for text in texts:
            if text.strip():
                result = analyzer.comprehensive_analysis(text)
                results.append({
                    'text': text,
                    'sentiment': result['final_sentiment'],
                    'textblob_polarity': result['textblob']['polarity'],
                    'vader_compound': result['vader']['compound']
                })
        
        return jsonify({'results': results})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
