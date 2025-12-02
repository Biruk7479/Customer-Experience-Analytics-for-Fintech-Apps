"""
Data Preprocessing Script
Task 1: Data Collection and Preprocessing

This script cleans and preprocesses the scraped review data:
- Removes duplicates
- Handles missing data
- Normalizes dates
- Cleans text data
- Saves cleaned CSV
"""

import pandas as pd
import re
import os
from datetime import datetime

def load_scraped_data(filepath='../data/scraped_reviews.csv'):
    """
    Load scraped review data from CSV
    
    Args:
        filepath (str): Path to scraped reviews CSV file
    
    Returns:
        pd.DataFrame: Loaded dataframe
    """
    try:
        df = pd.read_csv(filepath)
        print(f"Loaded {len(df)} reviews from {filepath}")
        return df
    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
        return None
    except Exception as e:
        print(f"Error loading data: {str(e)}")
        return None

def remove_duplicates(df):
    """
    Remove duplicate reviews based on review_id and review_text
    
    Args:
        df (pd.DataFrame): Input dataframe
    
    Returns:
        pd.DataFrame: Dataframe with duplicates removed
    """
    initial_count = len(df)
    
    # Remove duplicates based on review_id
    df = df.drop_duplicates(subset=['review_id'], keep='first')
    
    # Remove duplicates based on review_text (in case different IDs but same content)
    df = df.drop_duplicates(subset=['review_text', 'bank_name'], keep='first')
    
    removed_count = initial_count - len(df)
    print(f"\nRemoved {removed_count} duplicate reviews")
    print(f"Remaining reviews: {len(df)}")
    
    return df

def handle_missing_data(df):
    """
    Handle missing data in the dataframe
    
    Args:
        df (pd.DataFrame): Input dataframe
    
    Returns:
        pd.DataFrame: Dataframe with missing data handled
    """
    print("\n" + "="*60)
    print("Handling Missing Data")
    print("="*60)
    
    initial_count = len(df)
    
    # Check missing data before cleaning
    print("\nMissing data before cleaning:")
    missing_before = df.isnull().sum()
    print(missing_before[missing_before > 0])
    
    # Remove reviews with missing review_text (essential field)
    df = df.dropna(subset=['review_text'])
    print(f"\nRemoved {initial_count - len(df)} reviews with missing text")
    
    # Remove reviews with missing rating (essential field)
    df = df.dropna(subset=['rating'])
    print(f"Reviews remaining: {len(df)}")
    
    # Handle missing dates - if date is missing, mark as 'Unknown'
    df['review_date'] = df['review_date'].fillna('Unknown')
    
    # Fill missing thumbs_up with 0
    df['thumbs_up'] = df['thumbs_up'].fillna(0).astype(int)
    
    # Check missing data after cleaning
    print("\nMissing data after cleaning:")
    missing_after = df.isnull().sum()
    print(missing_after[missing_after > 0] if any(missing_after > 0) else "No missing data")
    
    return df

def clean_text(text):
    """
    Clean review text
    
    Args:
        text (str): Raw review text
    
    Returns:
        str: Cleaned review text
    """
    if pd.isna(text) or not isinstance(text, str):
        return ""
    
    # Remove extra whitespace
    text = ' '.join(text.split())
    
    # Remove leading/trailing whitespace
    text = text.strip()
    
    return text

def normalize_dates(df):
    """
    Normalize date format to YYYY-MM-DD
    
    Args:
        df (pd.DataFrame): Input dataframe
    
    Returns:
        pd.DataFrame: Dataframe with normalized dates
    """
    print("\n" + "="*60)
    print("Normalizing Dates")
    print("="*60)
    
    def parse_date(date_str):
        """Parse date string to YYYY-MM-DD format"""
        if date_str == 'Unknown' or pd.isna(date_str):
            return 'Unknown'
        
        try:
            # Try parsing as datetime
            dt = pd.to_datetime(date_str)
            return dt.strftime('%Y-%m-%d')
        except:
            return 'Unknown'
    
    df['review_date'] = df['review_date'].apply(parse_date)
    
    # Show date range
    valid_dates = df[df['review_date'] != 'Unknown']['review_date']
    if len(valid_dates) > 0:
        print(f"Date range: {valid_dates.min()} to {valid_dates.max()}")
    print(f"Reviews with valid dates: {len(valid_dates)}")
    print(f"Reviews with unknown dates: {len(df) - len(valid_dates)}")
    
    return df

def validate_ratings(df):
    """
    Validate that ratings are between 1 and 5
    
    Args:
        df (pd.DataFrame): Input dataframe
    
    Returns:
        pd.DataFrame: Dataframe with validated ratings
    """
    print("\n" + "="*60)
    print("Validating Ratings")
    print("="*60)
    
    initial_count = len(df)
    
    # Remove reviews with invalid ratings (not between 1-5)
    df = df[(df['rating'] >= 1) & (df['rating'] <= 5)]
    
    removed_count = initial_count - len(df)
    if removed_count > 0:
        print(f"Removed {removed_count} reviews with invalid ratings")
    else:
        print("All ratings are valid (1-5)")
    
    # Ensure rating is integer
    df['rating'] = df['rating'].astype(int)
    
    print("\nRating distribution:")
    print(df['rating'].value_counts().sort_index())
    
    return df

def add_derived_features(df):
    """
    Add derived features for analysis
    
    Args:
        df (pd.DataFrame): Input dataframe
    
    Returns:
        pd.DataFrame: Dataframe with derived features
    """
    # Review length (character count)
    df['review_length'] = df['review_text'].str.len()
    
    # Review word count
    df['word_count'] = df['review_text'].str.split().str.len()
    
    # Sentiment category based on rating
    def categorize_sentiment(rating):
        if rating <= 2:
            return 'negative'
        elif rating == 3:
            return 'neutral'
        else:
            return 'positive'
    
    df['sentiment_category'] = df['rating'].apply(categorize_sentiment)
    
    return df

def preprocess_data(input_filepath='../data/scraped_reviews.csv', 
                    output_filepath='../data/cleaned_reviews.csv'):
    """
    Main preprocessing pipeline
    
    Args:
        input_filepath (str): Path to input CSV file
        output_filepath (str): Path to output CSV file
    
    Returns:
        pd.DataFrame: Cleaned dataframe
    """
    print("="*60)
    print("Data Preprocessing Pipeline")
    print("="*60)
    
    # Load data
    df = load_scraped_data(input_filepath)
    if df is None:
        return None
    
    initial_count = len(df)
    print(f"\nInitial review count: {initial_count}")
    
    # Step 1: Remove duplicates
    df = remove_duplicates(df)
    
    # Step 2: Handle missing data
    df = handle_missing_data(df)
    
    # Step 3: Clean text
    print("\n" + "="*60)
    print("Cleaning Text")
    print("="*60)
    df['review_text'] = df['review_text'].apply(clean_text)
    print("Text cleaning completed")
    
    # Step 4: Normalize dates
    df = normalize_dates(df)
    
    # Step 5: Validate ratings
    df = validate_ratings(df)
    
    # Step 6: Add derived features
    print("\n" + "="*60)
    print("Adding Derived Features")
    print("="*60)
    df = add_derived_features(df)
    print("Derived features added: review_length, word_count, sentiment_category")
    
    # Reorder columns for clarity
    column_order = [
        'review_id', 'bank_name', 'app_name', 'review_text', 'rating',
        'sentiment_category', 'review_date', 'thumbs_up', 'review_length',
        'word_count', 'source'
    ]
    df = df[column_order]
    
    # Save cleaned data
    os.makedirs(os.path.dirname(output_filepath), exist_ok=True)
    df.to_csv(output_filepath, index=False, encoding='utf-8')
    print(f"\n{'='*60}")
    print(f"Cleaned data saved to: {output_filepath}")
    
    # Final summary
    print("\n" + "="*60)
    print("PREPROCESSING SUMMARY")
    print("="*60)
    print(f"Initial reviews: {initial_count}")
    print(f"Final reviews: {len(df)}")
    print(f"Reviews removed: {initial_count - len(df)}")
    print(f"Data quality: {(len(df)/initial_count)*100:.1f}% retained")
    
    print(f"\nReviews per bank:")
    print(df['bank_name'].value_counts())
    
    print(f"\nSentiment distribution:")
    print(df['sentiment_category'].value_counts())
    
    print(f"\nAverage review length: {df['review_length'].mean():.0f} characters")
    print(f"Average word count: {df['word_count'].mean():.0f} words")
    
    # Check if we meet the minimum requirement (400 reviews per bank)
    print(f"\n{'='*60}")
    print("REQUIREMENT CHECK (400+ reviews per bank)")
    print("="*60)
    reviews_per_bank = df['bank_name'].value_counts()
    for bank, count in reviews_per_bank.items():
        status = "✓ PASS" if count >= 400 else "✗ FAIL"
        print(f"{bank}: {count} reviews - {status}")
    
    total_requirement = len(reviews_per_bank) * 400
    if len(df) >= total_requirement and all(reviews_per_bank >= 400):
        print(f"\n✓ All requirements met! Total: {len(df)} reviews")
    else:
        print(f"\n⚠ Warning: Some banks have less than 400 reviews")
    
    print("="*60)
    
    return df

if __name__ == "__main__":
    # Run preprocessing pipeline
    cleaned_df = preprocess_data()
