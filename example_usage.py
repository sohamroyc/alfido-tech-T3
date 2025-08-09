#!/usr/bin/env python3
"""
Example usage of the SentimentAnalyzer class
This script demonstrates how to use the sentiment analyzer programmatically
"""

from sentiment_analyzer import SentimentAnalyzer

def main():
    # Initialize the sentiment analyzer
    print("Initializing Sentiment Analyzer...")
    analyzer = SentimentAnalyzer()
    print("✅ Sentiment Analyzer ready!\n")
    
    # Example texts to analyze
    example_texts = [
        "I love this product! It's absolutely amazing and works perfectly.",
        "This is the worst experience I've ever had. Terrible service!",
        "The product is okay, nothing special but it works.",
        "I'm so excited about the new features! This is incredible!",
        "I'm disappointed with the quality. Not worth the money."
    ]
    
    print("=" * 60)
    print("SENTIMENT ANALYSIS EXAMPLES")
    print("=" * 60)
    
    for i, text in enumerate(example_texts, 1):
        print(f"\n📝 Example {i}:")
        print(f"Text: '{text}'")
        
        # Perform comprehensive analysis
        result = analyzer.comprehensive_analysis(text)
        
        # Display results
        print(f"🎯 Final Sentiment: {result['final_sentiment']}")
        print(f"📊 TextBlob Polarity: {result['textblob']['polarity']:.3f}")
        print(f"📊 TextBlob Subjectivity: {result['textblob']['subjectivity']:.3f}")
        print(f"📊 VADER Compound: {result['vader']['compound']:.3f}")
        print(f"📊 VADER Scores - Positive: {result['vader']['positive']:.3f}, Negative: {result['vader']['negative']:.3f}, Neutral: {result['vader']['neutral']:.3f}")
        print(f"🎲 Confidence Votes - Positive: {result['confidence']['positive_votes']}, Negative: {result['confidence']['negative_votes']}, Neutral: {result['confidence']['neutral_votes']}")
        print("-" * 60)
    
    # Demonstrate individual analysis methods
    print("\n" + "=" * 60)
    print("INDIVIDUAL ANALYSIS METHODS")
    print("=" * 60)
    
    test_text = "I'm really happy with the results!"
    
    print(f"\n📝 Test Text: '{test_text}'")
    
    # TextBlob analysis only
    textblob_result = analyzer.analyze_with_textblob(test_text)
    print(f"\n🔍 TextBlob Analysis:")
    print(f"   Sentiment: {textblob_result['sentiment']}")
    print(f"   Polarity: {textblob_result['polarity']:.3f}")
    print(f"   Subjectivity: {textblob_result['subjectivity']:.3f}")
    
    # VADER analysis only
    vader_result = analyzer.analyze_with_vader(test_text)
    print(f"\n🔍 VADER Analysis:")
    print(f"   Sentiment: {vader_result['sentiment']}")
    print(f"   Compound: {vader_result['compound']:.3f}")
    print(f"   Positive: {vader_result['positive']:.3f}")
    print(f"   Negative: {vader_result['negative']:.3f}")
    print(f"   Neutral: {vader_result['neutral']:.3f}")
    
    # Text preprocessing
    preprocessed = analyzer.preprocess_text(test_text)
    print(f"\n🔧 Preprocessed Text: '{preprocessed}'")
    
    print("\n" + "=" * 60)
    print("USAGE INSTRUCTIONS")
    print("=" * 60)
    print("""
1. WEB INTERFACE:
   - Run: python app.py
   - Open: http://localhost:5000
   - Enter text and click 'Analyze Sentiment'

2. PROGRAMMATIC USAGE:
   - Import: from sentiment_analyzer import SentimentAnalyzer
   - Initialize: analyzer = SentimentAnalyzer()
   - Analyze: result = analyzer.comprehensive_analysis(text)

3. AVAILABLE METHODS:
   - comprehensive_analysis(text): Complete analysis with both algorithms
   - analyze_with_textblob(text): TextBlob sentiment analysis only
   - analyze_with_vader(text): VADER sentiment analysis only
   - preprocess_text(text): Text preprocessing (lowercase, remove punctuation, etc.)

4. API ENDPOINTS (when running Flask app):
   - POST /analyze: Analyze single text
   - POST /batch_analyze: Analyze multiple texts
   """)

if __name__ == "__main__":
    main()
