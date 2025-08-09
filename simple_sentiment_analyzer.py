import re
from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

class SimpleSentimentAnalyzer:
    def __init__(self):
        self.vader_analyzer = SentimentIntensityAnalyzer()
        
    def preprocess_text(self, text):
        """Simple text preprocessing without NLTK dependencies"""
        text = text.lower()
        text = re.sub(r'[^\w\s]', '', text)
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    
    def analyze_with_textblob(self, text):
        """Analyze sentiment using TextBlob"""
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        
        if polarity > 0.1:
            sentiment = 'Positive'
        elif polarity < -0.1:
            sentiment = 'Negative'
        else:
            sentiment = 'Neutral'
            
        return {
            'polarity': polarity,
            'subjectivity': subjectivity,
            'sentiment': sentiment
        }
    
    def analyze_with_vader(self, text):
        """Analyze sentiment using VADER"""
        scores = self.vader_analyzer.polarity_scores(text)
        
        if scores['compound'] >= 0.05:
            sentiment = 'Positive'
        elif scores['compound'] <= -0.05:
            sentiment = 'Negative'
        else:
            sentiment = 'Neutral'
            
        return {
            'positive': scores['pos'],
            'negative': scores['neg'],
            'neutral': scores['neu'],
            'compound': scores['compound'],
            'sentiment': sentiment
        }
    
    def comprehensive_analysis(self, text):
        """Perform comprehensive sentiment analysis using both algorithms"""
        preprocessed_text = self.preprocess_text(text)
        
        textblob_result = self.analyze_with_textblob(text)
        vader_result = self.analyze_with_vader(text)
        
        sentiments = [textblob_result['sentiment'], vader_result['sentiment']]
        
        positive_count = sentiments.count('Positive')
        negative_count = sentiments.count('Negative')
        neutral_count = sentiments.count('Neutral')
        
        if positive_count > negative_count and positive_count > neutral_count:
            final_sentiment = 'Positive'
        elif negative_count > positive_count and negative_count > neutral_count:
            final_sentiment = 'Negative'
        else:
            final_sentiment = 'Neutral'
        
        return {
            'original_text': text,
            'preprocessed_text': preprocessed_text,
            'final_sentiment': final_sentiment,
            'textblob': textblob_result,
            'vader': vader_result,
            'confidence': {
                'positive_votes': positive_count,
                'negative_votes': negative_count,
                'neutral_votes': neutral_count
            }
        }

def main():
    """Example usage of the simple sentiment analyzer"""
    print("Initializing Simple Sentiment Analyzer...")
    analyzer = SimpleSentimentAnalyzer()
    print("✅ Simple Sentiment Analyzer ready!\n")
    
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

if __name__ == "__main__":
    main()
