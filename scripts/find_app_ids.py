"""
Direct app lookup with specific search terms
"""

from google_play_scraper import search, app
import time

# Try various search terms
search_terms = {
    'Bank of Abyssinia': [
        'boa mobile',
        'bank of abyssinia mobile',
        'boa mobile banking'
    ],
    'Dashen Bank': [
        'dashen bank sc',
        'dashen mobile',
        'dashen bank mobile'
    ]
}

def find_app_id(search_queries, bank_name):
    """Try multiple search queries to find the app"""
    print(f"\n{'='*70}")
    print(f"Searching for {bank_name}")
    print(f"{'='*70}")
    
    for query in search_queries:
        try:
            print(f"\nTrying query: '{query}'")
            results = search(query, lang='en', country='us', n_hits=3)
            
            for result in results:
                app_id = result.get('appId')
                if app_id:
                    # Verify it's a real app
                    try:
                        app_info = app(app_id)
                        print(f"  ✓ FOUND: {app_info['title']}")
                        print(f"    App ID: {app_id}")
                        print(f"    Developer: {app_info['developer']}")
                        print(f"    Rating: {app_info['score']}")
                        print(f"    Reviews: {app_info['reviews']}")
                        return app_id
                    except:
                        continue
            
            time.sleep(1)
        except Exception as e:
            print(f"  Error: {e}")
            continue
    
    print(f"  ✗ Could not find working app ID for {bank_name}")
    return None

if __name__ == "__main__":
    found_apps = {}
    
    for bank_name, queries in search_terms.items():
        app_id = find_app_id(queries, bank_name)
        if app_id:
            found_apps[bank_name] = app_id
        time.sleep(2)
    
    print(f"\n{'='*70}")
    print("SUMMARY")
    print(f"{'='*70}")
    for bank, app_id in found_apps.items():
        print(f"{bank}: {app_id}")
