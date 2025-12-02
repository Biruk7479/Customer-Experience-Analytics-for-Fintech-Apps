"""
Sentiment Analysis Script
Task 2: Sentiment and Thematic Analysis

This script performs sentiment analysis using multiple approaches:
1. DistilBERT (transformer-based)
2. VADER (rule-based)
3. TextBlob (simple lexicon-based)

Outputs: CSV with sentiment scores and labels
"""

import pandas as pd
import numpy as np
from transformers import pipeline
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from textblob import TextBlob
from tqdm import tqdm
import warnings
warnings.filterwarnings('ignore')

class SentimentAnalyzer:
    """Multi-model sentiment analyzer"""
    
    def __init__(self):
        print("Initializing sentiment analysis models...")
        print("="*70)
        
        # Load DistilBERT model (recommended in requirements)
        print("Loading DistilBERT model...")
        self.distilbert = pipeline(
            "sentiment-analysis",
            model="distilbert-base-uncased-finetuned-sst-2-english",
            device=-1  # CPU
        )
        print("✓ DistilBERT loaded")
        
        # Initialize VADER
        print("Loading VADER...")
        self.vader = SentimentIntensityAnalyzer()
        print("✓ VADER loaded")
        
        print("✓ All models ready\n")
    
    def analyze_distilbert(self, text):
        """
        Analyze sentiment using DistilBERT
        Returns: (label, score)
        """
        try:
            if not text or len(text.strip()) == 0:
                return 'neutral', 0.5
            
            # Truncate long texts (DistilBERT has 512 token limit)
            text = text[:512]
            result = self.distilbert(text)[0]
            label = result['label'].lower()  # 'positive' or 'negative'
            score = result['score']
            
            return label, score
        except Exception as e:
            return 'neutral', 0.5
    
    def analyze_vader(self, text):
        """
        Analyze sentiment using VADER
        Returns: (label, compound_score)
        """
        try:
            if not text or len(text.strip()) == 0:
                return 'neutral', 0.0
            
            scores = self.vader.polarity_scores(text)
            compound = scores['compound']
            
            # Classify based on compound score
            if compound >= 0.05:
                label = 'positive'
            elif compound <= -0.05:
                label = 'negative'
            else:
                label = 'neutral'
            
            return label, compound
        except Exception as e:
            return 'neutral', 0.0
    
    def analyze_textblob(self, text):
        """
        Analyze sentiment using TextBlob
        Returns: (label, polarity)
        """
        try:
            if not text or len(text.strip()) == 0:
                return 'neutral', 0.0
            
            blob = TextBlob(text)
            polarity = blob.sentiment.polarity
            
            # Classify based on polarity
            if polarity > 0.1:
                label = 'positive'
            elif polarity < -0.1:
                label = 'negative'
            else:
                label = 'neutral'
            
            return label, polarity
        except Exception as e:
            return 'neutral', 0.0
    
    def analyze_text(self, text):
        """
        Run all sentiment analysis models on a text
        Returns: dict with all results
        """
        distilbert_label, distilbert_score = self.analyze_distilbert(text)
        vader_label, vader_score = self.analyze_vader(text)
        textblob_label, textblob_score = self.analyze_textblob(text)
        
        # Primary sentiment (using DistilBERT as recommended)
        primary_label = distilbert_label
        primary_score = distilbert_score
        
        return {
            'sentiment_label': primary_label,
            'sentiment_score': primary_score,
            'distilbert_label': distilbert_label,
            'distilbert_score': distilbert_score,
            'vader_label': vader_label,
            'vader_score': vader_score,
            'textblob_label': textblob_label,
            'textblob_score': textblob_score
        }

def load_data(filepath='../data/cleaned_reviews.csv'):
    """Load cleaned review data"""
    print(f"Loading data from {filepath}...")
    df = pd.read_csv(filepath)
    print(f"✓ Loaded {len(df)} reviews\n")
    return df

def run_sentiment_analysis(df, sample_size=None):
    """
    Run sentiment analysis on all reviews
    
    Args:
        df (pd.DataFrame): Input dataframe
        sample_size (int): If set, only analyze a sample (for testing)
    
    Returns:
        pd.DataFrame: Dataframe with sentiment scores
    """
    print("="*70)
    print("RUNNING SENTIMENT ANALYSIS")
    print("="*70)
    
    # Initialize analyzer
    analyzer = SentimentAnalyzer()
    
    # Sample if requested
    if sample_size:
        print(f"\n⚠ Running on sample of {sample_size} reviews for testing")
        df = df.sample(n=sample_size, random_state=42)
    
    # Analyze each review
    print(f"\nAnalyzing {len(df)} reviews...")
    results = []
    
    for _, row in tqdm(df.iterrows(), total=len(df), desc="Processing"):
        sentiment_results = analyzer.analyze_text(row['review_text'])
        results.append(sentiment_results)
    
    # Add results to dataframe
    sentiment_df = pd.DataFrame(results)
    df_with_sentiment = pd.concat([df.reset_index(drop=True), sentiment_df], axis=1)
    
    return df_with_sentiment

def generate_summary_stats(df):
    """Generate and print summary statistics"""
    print("\n" + "="*70)
    print("SENTIMENT ANALYSIS SUMMARY")
    print("="*70)
    
    print(f"\nTotal reviews analyzed: {len(df)}")
    
    # Overall sentiment distribution
    print(f"\nSentiment Distribution (DistilBERT):")
    sentiment_counts = df['sentiment_label'].value_counts()
    for sentiment, count in sentiment_counts.items():
        pct = (count / len(df)) * 100
        print(f"  {sentiment.capitalize()}: {count} ({pct:.1f}%)")
    
    # Sentiment by bank
    print(f"\nSentiment by Bank:")
    for bank in df['bank_name'].unique():
        bank_df = df[df['bank_name'] == bank]
        print(f"\n  {bank}:")
        bank_sentiment = bank_df['sentiment_label'].value_counts()
        for sentiment, count in bank_sentiment.items():
            pct = (count / len(bank_df)) * 100
            print(f"    {sentiment.capitalize()}: {count} ({pct:.1f}%)")
    
    # Average sentiment scores by rating
    print(f"\nAverage DistilBERT Score by Star Rating:")
    for rating in sorted(df['rating'].unique()):
        rating_df = df[df['rating'] == rating]
        avg_score = rating_df['distilbert_score'].mean()
        dominant_sentiment = rating_df['sentiment_label'].mode()[0]
        print(f"  {int(rating)} stars: {avg_score:.3f} (mostly {dominant_sentiment})")
    
    # Model agreement
    print(f"\nModel Agreement:")
    agreement_all = (
        (df['distilbert_label'] == df['vader_label']) & 
        (df['vader_label'] == df['textblob_label'])
    ).sum()
    print(f"  All 3 models agree: {agreement_all} ({(agreement_all/len(df))*100:.1f}%)")
    
    agreement_2 = (
        (df['distilbert_label'] == df['vader_label']) |
        (df['distilbert_label'] == df['textblob_label']) |
        (df['vader_label'] == df['textblob_label'])
    ).sum()
    print(f"  At least 2 models agree: {agreement_2} ({(agreement_2/len(df))*100:.1f}%)")
    
    print("="*70)

def save_results(df, output_path='../data/sentiment_analysis.csv'):
    """Save sentiment analysis results"""
    df.to_csv(output_path, index=False, encoding='utf-8')
    print(f"\n✓ Results saved to: {output_path}")

def main():
    """Main execution pipeline"""
    print("="*70)
    print("  SENTIMENT ANALYSIS PIPELINE")
    print("  Task 2: Sentiment and Thematic Analysis")
    print("="*70)
    print()
    
    # Load data
    df = load_data()
    
    # Run sentiment analysis
    # For full analysis, remove sample_size parameter
    df_with_sentiment = run_sentiment_analysis(df)
    
    # Generate summary statistics
    generate_summary_stats(df_with_sentiment)
    
    # Save results
    save_results(df_with_sentiment)
    
    print("\n✓✓✓ Sentiment analysis complete!")
    
    return df_with_sentiment

if __name__ == "__main__":
    df = main()
