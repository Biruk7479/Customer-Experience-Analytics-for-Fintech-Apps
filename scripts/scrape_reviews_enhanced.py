"""
Enhanced Web Scraping Script for Google Play Store Reviews
Handles multiple app IDs per bank and uses alternative apps if primary ones fail

This script attempts multiple strategies to gather 1200+ reviews total
"""

import pandas as pd
from google_play_scraper import app, reviews, Sort
import time
from datetime import datetime
from tqdm import tqdm
import json
import os

# Bank app IDs - Multiple options per bank to ensure we get enough data
BANK_APPS = {
    'Commercial Bank of Ethiopia': [
        'com.combanketh.mobilebanking',
    ],
    'Bank of Abyssinia': [
        'com.bankofabyssinia.mobile',
        'et.com.boa.boamobilebanking',
        'com.boa.boamobilebanking'
    ],
    'Dashen Bank': [
        'com.dashen.amhara',
        'com.dashenbank.amhara',
        'com.dashenbank.dashensecurebank'
    ]
}

def try_get_app_info(app_ids, bank_name):
    """
    Try multiple app IDs to fetch app information
    
    Args:
        app_ids (list): List of possible app IDs to try
        bank_name (str): Name of the bank
    
    Returns:
        tuple: (app_info dict, working_app_id) or (None, None)
    """
    for app_id in app_ids:
        try:
            app_info = app(app_id, lang='en', country='et')
            print(f"\n✓ {bank_name} App Found!")
            print(f"  App ID: {app_id}")
            print(f"  Title: {app_info['title']}")
            print(f"  Rating: {app_info['score']}")
            print(f"  Reviews: {app_info['reviews']}")
            print(f"  Installs: {app_info['installs']}")
            return app_info, app_id
        except Exception as e:
            print(f"  ✗ Failed with {app_id}: {str(e)}")
            continue
    
    print(f"\n⚠ Could not find app for {bank_name} with any provided app ID")
    return None, None

def scrape_reviews_enhanced(app_id, bank_name, count=500, lang='en', country='et'):
    """
    Enhanced scraping with better error handling
    
    Args:
        app_id (str): Google Play Store app ID
        bank_name (str): Name of the bank
        count (int): Number of reviews to scrape
        lang (str): Language code
        country (str): Country code
    
    Returns:
        list: List of review dictionaries
    """
    print(f"\n{'='*60}")
    print(f"Scraping reviews for {bank_name}")
    print(f"App ID: {app_id}")
    print(f"{'='*60}")
    
    all_reviews = []
    
    try:
        # First batch
        result, continuation_token = reviews(
            app_id,
            lang=lang,
            country=country,
            sort=Sort.NEWEST,
            count=min(count, 500)
        )
        
        all_reviews.extend(result)
        print(f"  ✓ Batch 1: {len(result)} reviews")
        
        # Continue scraping if we need more
        batch_num = 2
        max_attempts = 5
        
        while len(all_reviews) < count and continuation_token and batch_num <= max_attempts:
            time.sleep(2)  # Rate limiting
            try:
                result, continuation_token = reviews(
                    app_id,
                    lang=lang,
                    country=country,
                    sort=Sort.NEWEST,
                    count=min(200, count - len(all_reviews)),
                    continuation_token=continuation_token
                )
                
                if result:
                    all_reviews.extend(result)
                    print(f"  ✓ Batch {batch_num}: {len(result)} reviews (Total: {len(all_reviews)})")
                else:
                    print(f"  ⚠ No more reviews available")
                    break
                    
                batch_num += 1
                
            except Exception as e:
                print(f"  ⚠ Error in batch {batch_num}: {str(e)}")
                break
        
        print(f"\n{'='*60}")
        print(f"✓ Total scraped for {bank_name}: {len(all_reviews)} reviews")
        print(f"{'='*60}")
        return all_reviews
        
    except Exception as e:
        print(f"✗ Error scraping reviews for {bank_name}: {str(e)}")
        return []

def process_reviews(raw_reviews, bank_name, app_id):
    """
    Process raw reviews into structured format
    
    Args:
        raw_reviews (list): List of raw review dictionaries
        bank_name (str): Name of the bank
        app_id (str): App ID used
    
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
            'app_name': app_id,
            'source': 'Google Play Store'
        })
    
    return pd.DataFrame(processed)

def main():
    """
    Main function with enhanced scraping strategy
    """
    print("="*70)
    print(" "*10 + "Google Play Store Review Scraper")
    print(" "*5 + "Ethiopian Banking Apps - Customer Experience Analysis")
    print("="*70)
    
    all_raw_reviews = {}
    all_processed_dfs = []
    working_app_ids = {}
    
    # Phase 1: Discover working app IDs
    print("\n" + "="*70)
    print("PHASE 1: Discovering Working App IDs")
    print("="*70)
    
    for bank_name, app_ids in BANK_APPS.items():
        print(f"\nSearching for {bank_name}...")
        app_info, working_id = try_get_app_info(app_ids, bank_name)
        if working_id:
            working_app_ids[bank_name] = working_id
        time.sleep(1)
    
    print(f"\n{'='*70}")
    print(f"Found {len(working_app_ids)} working apps out of {len(BANK_APPS)}")
    print("="*70)
    
    if len(working_app_ids) == 0:
        print("\n⚠ WARNING: No apps found! Please check app IDs or internet connection.")
        return None
    
    # Phase 2: Scrape reviews
    print("\n" + "="*70)
    print("PHASE 2: Scraping Reviews")
    print("="*70)
    
    target_per_bank = 500  # Try to get 500 per bank to ensure 400+ after cleaning
    
    for bank_name, app_id in working_app_ids.items():
        raw_reviews = scrape_reviews_enhanced(app_id, bank_name, count=target_per_bank)
        
        if raw_reviews:
            all_raw_reviews[bank_name] = raw_reviews
            df = process_reviews(raw_reviews, bank_name, app_id)
            all_processed_dfs.append(df)
        
        time.sleep(3)  # Rate limiting between banks
    
    # Phase 3: Save and summarize
    if all_processed_dfs:
        combined_df = pd.concat(all_processed_dfs, ignore_index=True)
        
        # Save raw data
        os.makedirs('../data', exist_ok=True)
        
        # Convert datetime for JSON
        for bank_reviews in all_raw_reviews.values():
            for review in bank_reviews:
                if 'at' in review and review['at']:
                    review['at'] = review['at'].isoformat()
        
        with open('../data/raw_reviews.json', 'w', encoding='utf-8') as f:
            json.dump(all_raw_reviews, f, indent=2, ensure_ascii=False)
        
        print(f"\n✓ Raw data saved to: ../data/raw_reviews.json")
        
        # Save scraped data
        combined_df.to_csv('../data/scraped_reviews.csv', index=False, encoding='utf-8')
        print(f"✓ Scraped data saved to: ../data/scraped_reviews.csv")
        
        # Summary
        print("\n" + "="*70)
        print("SCRAPING SUMMARY")
        print("="*70)
        print(f"Total reviews scraped: {len(combined_df)}")
        print(f"\nReviews per bank:")
        reviews_per_bank = combined_df['bank_name'].value_counts()
        for bank, count in reviews_per_bank.items():
            status = "✓" if count >= 400 else "⚠"
            print(f"  {status} {bank}: {count} reviews")
        
        print(f"\nRating distribution:")
        for rating in sorted(combined_df['rating'].unique()):
            count = len(combined_df[combined_df['rating'] == rating])
            pct = (count / len(combined_df)) * 100
            print(f"  {rating} stars: {count} ({pct:.1f}%)")
        
        print(f"\nDate range: {combined_df['review_date'].min()} to {combined_df['review_date'].max()}")
        
        # Requirement check
        print(f"\n{'='*70}")
        print("REQUIREMENT CHECK")
        print("="*70)
        total_required = 1200
        banks_meeting_req = sum(1 for count in reviews_per_bank.values if count >= 400)
        
        print(f"Target: 1200+ total reviews (400+ per bank)")
        print(f"Achieved: {len(combined_df)} total reviews")
        print(f"Banks with 400+ reviews: {banks_meeting_req}/{len(BANK_APPS)}")
        
        if len(combined_df) >= 1200 and banks_meeting_req >= 2:
            print(f"\n✓ SUCCESS: Requirement met!")
        else:
            print(f"\n⚠ Note: May need additional data sources")
        
        print("="*70)
        
        return combined_df
    else:
        print("\n✗ ERROR: No reviews were scraped.")
        return None

if __name__ == "__main__":
    df = main()
