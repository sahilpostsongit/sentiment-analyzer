from textblob import TextBlob
import re

class SentimentAnalyzer:
    def __init__(self):
        self.emotion_keywords = {
            'joy': ['happy', 'joy', 'excited', 'wonderful', 'fantastic', 'great', 'amazing', 'love', 'excellent'],
            'sadness': ['sad', 'unhappy', 'depressed', 'miserable', 'terrible', 'awful', 'horrible', 'hate'],
            'anger': ['angry', 'furious', 'mad', 'annoyed', 'irritated', 'outraged', 'disgusted'],
            'fear': ['scared', 'afraid', 'worried', 'anxious', 'nervous', 'frightened', 'terrified'],
            'surprise': ['surprised', 'shocked', 'amazed', 'astonished', 'unexpected', 'wow']
        }
    
    def clean_text(self, text):
        text = re.sub(r'http\S+|www.\S+', '', text)
        text = re.sub(r'[^\w\s.,!?-]', '', text)
        return text.strip()
    
    def detect_emotions(self, text):
        text_lower = text.lower()
        detected_emotions = []
        
        for emotion, keywords in self.emotion_keywords.items():
            if any(keyword in text_lower for keyword in keywords):
                detected_emotions.append(emotion)
        
        return detected_emotions if detected_emotions else ['neutral']
    
    def analyze(self, text):
        cleaned_text = self.clean_text(text)
        blob = TextBlob(cleaned_text)
        
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        
        if polarity > 0.1:
            sentiment = 'positive'
        elif polarity < -0.1:
            sentiment = 'negative'
        else:
            sentiment = 'neutral'
        
        confidence = min(abs(polarity) * 100, 100)
        emotions = self.detect_emotions(text)
        
        words = cleaned_text.split()
        word_count = len(words)
        
        sentences = blob.sentences
        sentence_sentiments = [sent.sentiment.polarity for sent in sentences]
        
        analysis_details = {
            'sentence_count': len(sentences),
            'average_sentence_sentiment': round(sum(sentence_sentiments) / len(sentence_sentiments), 3) if sentence_sentiments else 0,
            'positive_sentences': sum(1 for s in sentence_sentiments if s > 0.1),
            'negative_sentences': sum(1 for s in sentence_sentiments if s < -0.1),
            'neutral_sentences': sum(1 for s in sentence_sentiments if -0.1 <= s <= 0.1)
        }
        
        return {
            'sentiment': sentiment,
            'polarity': round(polarity, 3),
            'subjectivity': round(subjectivity, 3),
            'confidence': round(confidence, 2),
            'emotions': emotions,
            'word_count': word_count,
            'analysis_details': analysis_details
        }