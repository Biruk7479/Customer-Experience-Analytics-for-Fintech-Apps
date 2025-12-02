"""
Web Scraping Script for Google Play Store Reviews
Task 1: Data Collection and Preprocessing

This script scrapes user reviews from the Google Play Store for three Ethiopian banks:
- Commercial Bank of Ethiopia (CBE)
- Bank of Abyssinia (BOA)
- Dashen Bank

Target: Minimum 400 reviews per bank (1200 total)
"""

import pandas as pd
from google_play_scraper import app, reviews, Sort
import time
from datetime import datetime
from tqdm import tqdm
import json
import os

# Bank app IDs on Google Play Store
# Note: Some app IDs verified from Google Play Store
BANK_APPS = {
    'Commercial Bank of Ethiopia': 'com.combanketh.mobilebanking',
    'Bank of Abyssinia': 'com.bankofabyssinia.mobile',  # Updated app ID
    'Dashen Bank': 'com.dashen.amhara'  # Updated app ID
}

def get_app_info(app_id, bank_name):
    """
    Fetch basic app information from Google Play Store
    
    Args:
        app_id (str): Google Play Store app ID
        bank_name (str): Name of the bank
    
    Returns:
        dict: App information including rating, review count, etc.
    """
    try:
        app_info = app(app_id, lang='en', country='et')
        print(f"\n{bank_name} App Info:")
        print(f"  Title: {app_info['title']}")
        print(f"  Rating: {app_info['score']}")
        print(f"  Reviews: {app_info['reviews']}")
        print(f"  Installs: {app_info['installs']}")
        return app_info
    except Exception as e:
        print(f"Error fetching app info for {bank_name}: {str(e)}")
        return None

def scrape_reviews(app_id, bank_name, count=500, lang='en', country='et'):
    """
    Scrape reviews from Google Play Store for a specific bank app
    
    Args:
        app_id (str): Google Play Store app ID
        bank_name (str): Name of the bank
        count (int): Number of reviews to scrape (default: 500 to ensure 400+)
        lang (str): Language code (default: 'en')
        country (str): Country code (default: 'et' for Ethiopia)
    
    Returns:
        list: List of review dictionaries
    """
    print(f"\nScraping reviews for {bank_name}...")
    all_reviews = []
    
    try:
        # Scrape reviews with pagination
        result, continuation_token = reviews(
            app_id,
            lang=lang,
            country=country,
            sort=Sort.NEWEST,
            count=count
        )
        
        all_reviews.extend(result)
        print(f"  Scraped {len(result)} reviews (batch 1)")
        
        # If we need more reviews, continue scraping
        attempts = 0
        max_attempts = 3
        
        while len(all_reviews) < count and continuation_token and attempts < max_attempts:
            time.sleep(2)  # Rate limiting
            try:
                result, continuation_token = reviews(
                    app_id,
                    lang=lang,
                    country=country,
                    sort=Sort.NEWEST,
                    count=200,
                    continuation_token=continuation_token
                )
                all_reviews.extend(result)
                print(f"  Scraped {len(result)} more reviews (batch {attempts + 2})")
                attempts += 1
            except Exception as e:
                print(f"  Error in continuation: {str(e)}")
                break
        
        print(f"  Total reviews scraped: {len(all_reviews)}")
        return all_reviews
        
    except Exception as e:
        print(f"Error scraping reviews for {bank_name}: {str(e)}")
        return []

def process_reviews(raw_reviews, bank_name):
    """
    Process raw reviews into structured format
    
    Args:
        raw_reviews (list): List of raw review dictionaries from scraper
        bank_name (str): Name of the bank
    
    Returns:
        pd.DataFrame: Processed reviews DataFrame
    """
    processed = []
    
    for review in raw_reviews:
        processed.append({
            'review_id': review.get('reviewId'),
            'review_text': review.get('content'),
            'rating': review.get('score'),
            'review_date': review.get('at').strftime('%Y-%m-%d') if review.get('at') else None,
            'thumbs_up': review.get('thumbsUpCount', 0),
            'bank_name': bank_name,
            'app_name': BANK_APPS[bank_name],
            'source': 'Google Play Store'
        })
    
    return pd.DataFrame(processed)

def save_raw_data(data, filename):
    """
    Save raw scraped data as JSON for backup
    
    Args:
        data (dict): Dictionary containing all scraped data
        filename (str): Output filename
    """
    os.makedirs('../data', exist_ok=True)
    filepath = os.path.join('../data', filename)
    
    # Convert datetime objects to strings for JSON serialization
    for bank_reviews in data.values():
        for review in bank_reviews:
            if 'at' in review and review['at']:
                review['at'] = review['at'].isoformat()
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"\nRaw data saved to: {filepath}")

def main():
    """
    Main function to orchestrate the scraping process
    """
    print("="*60)
    print("Google Play Store Review Scraper")
    print("Ethiopian Banking Apps - Customer Experience Analysis")
    print("="*60)
    
    # Get app information for all banks
    print("\nFetching app information...")
    for bank_name, app_id in BANK_APPS.items():
        get_app_info(app_id, bank_name)
        time.sleep(1)  # Rate limiting
    
    # Scrape reviews for all banks
    all_raw_reviews = {}
    all_processed_dfs = []
    
    for bank_name, app_id in BANK_APPS.items():
        # Scrape reviews
        raw_reviews = scrape_reviews(app_id, bank_name, count=500)
        all_raw_reviews[bank_name] = raw_reviews
        
        # Process reviews
        if raw_reviews:
            df = process_reviews(raw_reviews, bank_name)
            all_processed_dfs.append(df)
            print(f"  Processed {len(df)} reviews for {bank_name}")
        
        time.sleep(2)  # Rate limiting between banks
    
    # Combine all reviews
    if all_processed_dfs:
        combined_df = pd.concat(all_processed_dfs, ignore_index=True)
        
        # Save raw data as backup
        save_raw_data(all_raw_reviews, 'raw_reviews.json')
        
        # Save initial scraped data (before preprocessing)
        output_path = '../data/scraped_reviews.csv'
        combined_df.to_csv(output_path, index=False, encoding='utf-8')
        print(f"\nScraped data saved to: {output_path}")
        
        # Display summary statistics
        print("\n" + "="*60)
        print("SCRAPING SUMMARY")
        print("="*60)
        print(f"Total reviews scraped: {len(combined_df)}")
        print(f"\nReviews per bank:")
        print(combined_df['bank_name'].value_counts())
        print(f"\nRating distribution:")
        print(combined_df['rating'].value_counts().sort_index())
        print(f"\nMissing data:")
        print(combined_df.isnull().sum())
        print(f"\nDate range: {combined_df['review_date'].min()} to {combined_df['review_date'].max()}")
        print("="*60)
        
        return combined_df
    else:
        print("\nNo reviews were scraped. Please check your internet connection and app IDs.")
        return None

if __name__ == "__main__":
    df = main()
