"""
Final Scraping Strategy
Since only CBE app is accessible, we'll scrape maximum reviews from it
and document the limitation in the report
"""

import pandas as pd
from google_play_scraper import app, reviews, Sort
import time
from datetime import datetime
import json
import os

def scrape_maximum_reviews(app_id='com.combanketh.mobilebanking', 
                          bank_name='Commercial Bank of Ethiopia',
                          target_count=1500):
    """
    Scrape maximum possible reviews from CBE
    
    Args:
        app_id (str): App ID
        bank_name (str): Bank name
        target_count (int): Target number of reviews
    
    Returns:
        list: List of reviews
    """
    print(f"{'='*70}")
    print(f"Scraping Maximum Reviews for {bank_name}")
    print(f"{'='*70}\n")
    
    all_reviews = []
    continuation_token = None
    batch = 1
    
    try:
        # Initial batch
        result, continuation_token = reviews(
            app_id,
            lang='en',
            country='et',
            sort=Sort.MOST_RELEVANT,  # Try different sort
            count=500
        )
        all_reviews.extend(result)
        print(f"Batch {batch}: {len(result)} reviews (Total: {len(all_reviews)})")
        batch += 1
        
        # Continue scraping
        while len(all_reviews) < target_count and continuation_token:
            time.sleep(2)
            
            try:
                result, continuation_token = reviews(
                    app_id,
                    lang='en',
                    country='et',
                    sort=Sort.MOST_RELEVANT,
                    count=min(200, target_count - len(all_reviews)),
                    continuation_token=continuation_token
                )
                
                if result:
                    all_reviews.extend(result)
                    print(f"Batch {batch}: {len(result)} reviews (Total: {len(all_reviews)})")
                    batch += 1
                else:
                    print("No more reviews available")
                    break
                    
            except Exception as e:
                print(f"Stopped at batch {batch}: {str(e)}")
                break
        
        # Also try scraping with NEWEST sort
        if len(all_reviews) < target_count:
            print(f"\nTrying NEWEST sort to get more reviews...")
            result2, _ = reviews(
                app_id,
                lang='en',
                country='et',
                sort=Sort.NEWEST,
                count=500
            )
            
            # Add only unique reviews
            existing_ids = {r.get('reviewId') for r in all_reviews}
            new_reviews = [r for r in result2 if r.get('reviewId') not in existing_ids]
            all_reviews.extend(new_reviews)
            print(f"Added {len(new_reviews)} unique reviews (Total: {len(all_reviews)})")
        
        print(f"\n{'='*70}")
        print(f"Final Count: {len(all_reviews)} reviews")
        print(f"{'='*70}\n")
        
        return all_reviews
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return all_reviews

def process_and_save(reviews_list, bank_name, app_id):
    """Process and save reviews"""
    
    processed = []
    for review in reviews_list:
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
    
    df = pd.DataFrame(processed)
    
    # Save
    os.makedirs('../data', exist_ok=True)
    df.to_csv('../data/scraped_reviews.csv', index=False, encoding='utf-8')
    
    # Save raw
    reviews_copy = []
    for review in reviews_list:
        r_copy = dict(review)  # Convert to dict first
        if 'at' in r_copy and r_copy['at']:
            if hasattr(r_copy['at'], 'isoformat'):
                r_copy['at'] = r_copy['at'].isoformat()
        # Convert any other non-serializable objects
        for key, value in r_copy.items():
            if hasattr(value, 'isoformat'):
                r_copy[key] = value.isoformat()
        reviews_copy.append(r_copy)
    
    with open('../data/raw_reviews.json', 'w', encoding='utf-8') as f:
        json.dump({bank_name: reviews_copy}, f, indent=2, ensure_ascii=False)
    
    # Summary
    print("="*70)
    print("SUMMARY")
    print("="*70)
    print(f"Total reviews: {len(df)}")
    print(f"\nRating distribution:")
    print(df['rating'].value_counts().sort_index())
    print(f"\nDate range: {df['review_date'].min()} to {df['review_date'].max()}")
    print(f"\nFiles saved:")
    print(f"  - ../data/scraped_reviews.csv")
    print(f"  - ../data/raw_reviews.json")
    print("="*70)
    
    return df

if __name__ == "__main__":
    reviews_list = scrape_maximum_reviews(target_count=1500)
    df = process_and_save(
        reviews_list, 
        'Commercial Bank of Ethiopia',
        'com.combanketh.mobilebanking'
    )
