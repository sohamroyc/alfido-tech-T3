# 🤖 Sentiment Analyzer

A powerful sentiment analysis tool that uses multiple NLP algorithms to analyze the sentiment of text. This project provides both a web interface and programmatic API for sentiment analysis.

## ✨ Features

- **Dual Algorithm Analysis**: Uses both TextBlob and VADER sentiment analysis
- **Comprehensive Results**: Provides polarity, subjectivity, and confidence scores
- **Web Interface**: Beautiful, modern web UI for easy interaction
- **API Endpoints**: RESTful API for programmatic access
- **Batch Processing**: Analyze multiple texts at once
- **Text Preprocessing**: Automatic text cleaning and normalization

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install flask textblob vaderSentiment
```

### 2. Run the Web Application

```bash
python simple_app.py
```

### 3. Open Your Browser

Navigate to: **http://localhost:5000**

## 📖 How to Use

### Web Interface

1. **Start the server**: Run `python simple_app.py`
2. **Open browser**: Go to `http://localhost:5000`
3. **Enter text**: Type or paste your text in the text area
4. **Analyze**: Click "Analyze Sentiment" button
5. **View results**: See detailed sentiment analysis results

### Programmatic Usage

```python
from simple_sentiment_analyzer import SimpleSentimentAnalyzer

# Initialize the analyzer
analyzer = SimpleSentimentAnalyzer()

# Analyze a single text
text = "I love this product! It's amazing!"
result = analyzer.comprehensive_analysis(text)

print(f"Sentiment: {result['final_sentiment']}")
print(f"TextBlob Polarity: {result['textblob']['polarity']}")
print(f"VADER Compound: {result['vader']['compound']}")
```

### API Usage

#### Single Text Analysis
```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "I love this product!"}'
```

#### Batch Analysis
```bash
curl -X POST http://localhost:5000/batch_analyze \
  -H "Content-Type: application/json" \
  -d '{"texts": ["I love this!", "I hate this!", "This is okay."]}'
```

## 📊 Understanding Results

### Sentiment Categories
- **Positive**: Text expresses positive emotions/opinions
- **Negative**: Text expresses negative emotions/opinions  
- **Neutral**: Text is neither clearly positive nor negative

### Metrics Explained

#### TextBlob Analysis
- **Polarity**: Range from -1 (very negative) to +1 (very positive)
- **Subjectivity**: Range from 0 (objective) to 1 (subjective)

#### VADER Analysis
- **Compound**: Normalized score from -1 to +1
- **Positive**: Proportion of positive words
- **Negative**: Proportion of negative words
- **Neutral**: Proportion of neutral words

#### Confidence
- **Votes**: How many algorithms agree on the sentiment
- **Final Sentiment**: Determined by majority vote

## 🛠️ Available Methods

### SimpleSentimentAnalyzer Class

```python
analyzer = SimpleSentimentAnalyzer()

# Comprehensive analysis (recommended)
result = analyzer.comprehensive_analysis(text)

# Individual algorithm analysis
textblob_result = analyzer.analyze_with_textblob(text)
vader_result = analyzer.analyze_with_vader(text)

# Text preprocessing
cleaned_text = analyzer.preprocess_text(text)
```

## 📁 Project Structure

```
task 3/
├── simple_sentiment_analyzer.py    # Core sentiment analysis logic
├── simple_app.py                   # Flask web application
├── sentiment_analyzer.py           # Full version with NLTK
├── app.py                         # Full Flask app
├── example_usage.py               # Example programmatic usage
├── requirements.txt               # Dependencies
├── templates/
│   └── index.html                # Web interface
└── README.md                     # This file
```

## 🔧 Configuration

### Web Server Settings
- **Host**: `0.0.0.0` (accessible from any IP)
- **Port**: `5000`
- **Debug Mode**: Enabled for development

### Sentiment Thresholds
- **TextBlob**: ±0.1 for positive/negative classification
- **VADER**: ±0.05 for positive/negative classification

## 📝 Example Output

```
📝 Example: 'I love this product! It's absolutely amazing!'
🎯 Final Sentiment: Positive
📊 TextBlob Polarity: 0.742
📊 TextBlob Subjectivity: 0.833
📊 VADER Compound: 0.930
📊 VADER Scores - Positive: 0.646, Negative: 0.000, Neutral: 0.354
🎲 Confidence Votes - Positive: 2, Negative: 0, Neutral: 0
```

## 🚨 Troubleshooting

### Common Issues

1. **ModuleNotFoundError**: Install missing dependencies
   ```bash
   pip install flask textblob vaderSentiment
   ```

2. **Port already in use**: Change port in `simple_app.py`
   ```python
   app.run(debug=True, host='0.0.0.0', port=5001)
   ```

3. **NLTK data issues**: Use `simple_sentiment_analyzer.py` instead of full version

### Performance Tips

- For large datasets, use batch analysis
- Consider caching results for repeated analyses
- Use text preprocessing for better accuracy

## 🤝 Contributing

Feel free to contribute by:
- Reporting bugs
- Suggesting new features
- Improving documentation
- Adding new sentiment analysis algorithms

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **TextBlob**: For sentiment analysis capabilities
- **VADER**: For lexicon-based sentiment analysis
- **Flask**: For the web framework
- **NLTK**: For natural language processing tools

---

**Happy Sentiment Analyzing! 🎉**
