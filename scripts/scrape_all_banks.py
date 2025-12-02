"""
Complete Scraping Script for All Three Banks
Uses the verified app IDs
"""

import pandas as pd
from google_play_scraper import app, reviews, Sort
import time
from datetime import datetime
import json
import os

# Verified app IDs
BANK_APPS = {
    'Commercial Bank of Ethiopia': 'com.combanketh.mobilebanking',
    'Bank of Abyssinia': 'com.boa.boaMobileBanking',
    'Dashen Bank': 'com.dashen.dashensuperapp'
}

def get_app_info(app_id, bank_name):
    """Fetch and display app information"""
    try:
        app_info = app(app_id)
        print(f"\n{bank_name}")
        print(f"  Title: {app_info['title']}")
        print(f"  Rating: {app_info['score']:.2f}")
        print(f"  Total Reviews: {app_info['reviews']}")
        print(f"  Installs: {app_info['installs']}")
        return app_info
    except Exception as e:
        print(f"  Error: {e}")
        return None

def scrape_reviews_for_bank(app_id, bank_name, target=500):
    """Scrape reviews for a specific bank"""
    print(f"\n{'='*70}")
    print(f"Scraping: {bank_name}")
    print(f"{'='*70}")
    
    all_reviews = []
    continuation_token = None
    batch = 1
    
    try:
        # Initial batch with MOST_RELEVANT sort
        result, continuation_token = reviews(
            app_id,
            lang='en',
            country='us',
            sort=Sort.MOST_RELEVANT,
            count=min(500, target)
        )
        all_reviews.extend(result)
        print(f"Batch {batch} (MOST_RELEVANT): {len(result)} reviews")
        batch += 1
        
        # Continue with same sort if needed
        while len(all_reviews) < target and continuation_token and batch <= 4:
            time.sleep(2)
            try:
                result, continuation_token = reviews(
                    app_id,
                    lang='en',
                    country='us',
                    sort=Sort.MOST_RELEVANT,
                    count=min(200, target - len(all_reviews)),
                    continuation_token=continuation_token
                )
                if result:
                    all_reviews.extend(result)
                    print(f"Batch {batch}: {len(result)} reviews (Total: {len(all_reviews)})")
                    batch += 1
                else:
                    break
            except Exception as e:
                print(f"Stopped: {e}")
                break
        
        # If still need more, try NEWEST sort
        if len(all_reviews) < target:
            time.sleep(2)
            print(f"\nSwitching to NEWEST sort...")
            try:
                result2, _ = reviews(
                    app_id,
                    lang='en',
                    country='us',
                    sort=Sort.NEWEST,
                    count=min(500, target - len(all_reviews))
                )
                
                # Add only unique reviews
                existing_ids = {r.get('reviewId') for r in all_reviews}
                new_reviews = [r for r in result2 if r.get('reviewId') not in existing_ids]
                all_reviews.extend(new_reviews)
                print(f"Added {len(new_reviews)} unique reviews from NEWEST")
            except Exception as e:
                print(f"Could not get NEWEST: {e}")
        
        # If still need more, try RATING sort
        if len(all_reviews) < target:
            time.sleep(2)
            print(f"\nSwitching to RATING sort...")
            try:
                result3, _ = reviews(
                    app_id,
                    lang='en',
                    country='us',
                    sort=Sort.RATING,
                    count=min(500, target - len(all_reviews))
                )
                
                # Add only unique reviews
                existing_ids = {r.get('reviewId') for r in all_reviews}
                new_reviews = [r for r in result3 if r.get('reviewId') not in existing_ids]
                all_reviews.extend(new_reviews)
                print(f"Added {len(new_reviews)} unique reviews from RATING")
            except Exception as e:
                print(f"Could not get RATING: {e}")
        
        print(f"\n{'='*70}")
        print(f"✓ Total for {bank_name}: {len(all_reviews)} reviews")
        print(f"{'='*70}")
        
        return all_reviews
        
    except Exception as e:
        print(f"Error scraping {bank_name}: {e}")
        return all_reviews

def process_reviews(reviews_list, bank_name, app_id):
    """Convert reviews to DataFrame"""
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
    return pd.DataFrame(processed)

def main():
    """Main scraping orchestrator"""
    print("="*70)
    print("  ETHIOPIAN BANKING APPS - REVIEW SCRAPER")
    print("  Customer Experience Analytics Project")
    print("="*70)
    
    # Show app info
    print("\nAPP INFORMATION:")
    print("="*70)
    for bank_name, app_id in BANK_APPS.items():
        get_app_info(app_id, bank_name)
        time.sleep(1)
    
    # Scrape all banks
    print("\n\nSTARTING SCRAPING PROCESS:")
    print("="*70)
    
    all_raw_reviews = {}
    all_dfs = []
    
    for bank_name, app_id in BANK_APPS.items():
        reviews_list = scrape_reviews_for_bank(app_id, bank_name, target=500)
        
        if reviews_list:
            all_raw_reviews[bank_name] = reviews_list
            df = process_reviews(reviews_list, bank_name, app_id)
            all_dfs.append(df)
        
        time.sleep(3)  # Rate limiting between banks
    
    # Combine and save
    if all_dfs:
        combined_df = pd.concat(all_dfs, ignore_index=True)
        
        # Save CSV
        os.makedirs('../data', exist_ok=True)
        combined_df.to_csv('../data/scraped_reviews.csv', index=False, encoding='utf-8')
        print(f"\n✓ Saved: ../data/scraped_reviews.csv")
        
        # Save JSON (raw backup)
        raw_data_serializable = {}
        for bank, reviews_list in all_raw_reviews.items():
            serializable_reviews = []
            for review in reviews_list:
                r_copy = dict(review)
                for key, value in r_copy.items():
                    if hasattr(value, 'isoformat'):
                        r_copy[key] = value.isoformat()
                serializable_reviews.append(r_copy)
            raw_data_serializable[bank] = serializable_reviews
        
        with open('../data/raw_reviews.json', 'w', encoding='utf-8') as f:
            json.dump(raw_data_serializable, f, indent=2, ensure_ascii=False)
        print(f"✓ Saved: ../data/raw_reviews.json")
        
        # Final summary
        print("\n" + "="*70)
        print("FINAL SUMMARY")
        print("="*70)
        print(f"Total reviews scraped: {len(combined_df)}")
        
        print(f"\nReviews per bank:")
        for bank, count in combined_df['bank_name'].value_counts().items():
            status = "✓" if count >= 400 else "⚠"
            print(f"  {status} {bank}: {count} reviews")
        
        print(f"\nOverall rating distribution:")
        for rating in sorted(combined_df['rating'].unique()):
            count = len(combined_df[combined_df['rating'] == rating])
            pct = (count / len(combined_df)) * 100
            print(f"  {int(rating)} stars: {count:4d} ({pct:5.1f}%)")
        
        print(f"\nDate range: {combined_df['review_date'].min()} to {combined_df['review_date'].max()}")
        
        # Requirement check
        print(f"\n{'='*70}")
        print("REQUIREMENT CHECK")
        print("="*70)
        reviews_per_bank = combined_df['bank_name'].value_counts()
        total_meets = sum(1 for count in reviews_per_bank.values if count >= 400)
        
        print(f"Target: 1,200+ total reviews (400+ per bank)")
        print(f"Achieved: {len(combined_df)} total reviews")
        print(f"Banks meeting requirement: {total_meets}/3")
        
        if len(combined_df) >= 1200:
            print(f"\n✓✓✓ SUCCESS! All requirements met!")
        else:
            print(f"\n⚠ Close to target. Proceeding with available data.")
        
        print("="*70)
        
        return combined_df
    
    return None

if __name__ == "__main__":
    df = main()
