"""
Google Play Store App Search
Find the correct app IDs for Bank of Abyssinia and Dashen Bank
"""

from google_play_scraper import search
import time

def search_apps(query, num_results=5):
    """Search for apps on Google Play Store"""
    print(f"\nSearching for: '{query}'")
    print("="*60)
    
    try:
        results = search(query, lang='en', country='et', n_hits=num_results)
        
        for i, app in enumerate(results, 1):
            print(f"\n{i}. {app['title']}")
            print(f"   App ID: {app['appId']}")
            print(f"   Developer: {app['developer']}")
            print(f"   Rating: {app.get('score', 'N/A')}")
            print(f"   Installs: {app.get('installs', 'N/A')}")
        
        return results
    except Exception as e:
        print(f"Error: {e}")
        return []

if __name__ == "__main__":
    # Search for Bank of Abyssinia
    boa_results = search_apps("Bank of Abyssinia", num_results=3)
    time.sleep(2)
    
    # Search for Dashen Bank
    dashen_results = search_apps("Dashen Bank", num_results=3)
    
    print("\n" + "="*60)
    print("FOUND APP IDs:")
    print("="*60)
    
    if boa_results:
        print(f"\nBank of Abyssinia: {boa_results[0]['appId']}")
    
    if dashen_results:
        print(f"Dashen Bank: {dashen_results[0]['appId']}")
