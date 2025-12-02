"""
Keyword Extraction and Thematic Analysis
Task 2: Sentiment and Thematic Analysis

This script:
1. Extracts keywords using TF-IDF and spaCy
2. Identifies common themes across reviews
3. Clusters keywords into 3-5 themes per bank
4. Saves results for visualization and reporting
"""

import pandas as pd
import numpy as np
import spacy
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
from collections import Counter, defaultdict
import re
from tqdm import tqdm
import warnings
warnings.filterwarnings('ignore')

# Load spaCy model
print("Loading spaCy model...")
nlp = spacy.load('en_core_web_sm')
print("✓ spaCy model loaded\n")

class KeywordExtractor:
    """Extract keywords and themes from reviews"""
    
    def __init__(self, df):
        self.df = df
        self.keywords_by_bank = {}
        self.themes_by_bank = {}
    
    def preprocess_text(self, text):
        """Clean and preprocess text for keyword extraction"""
        if not isinstance(text, str):
            return ""
        
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters but keep spaces
        text = re.sub(r'[^a-z\s]', ' ', text)
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text
    
    def extract_tfidf_keywords(self, texts, top_n=50):
        """Extract keywords using TF-IDF"""
        # Preprocess texts
        processed_texts = [self.preprocess_text(text) for text in texts]
        
        # TF-IDF vectorization
        vectorizer = TfidfVectorizer(
            max_features=500,
            ngram_range=(1, 3),  # Unigrams, bigrams, and trigrams
            min_df=3,  # Appear in at least 3 documents
            max_df=0.7,  # Appear in at most 70% of documents
            stop_words='english'
        )
        
        try:
            tfidf_matrix = vectorizer.fit_transform(processed_texts)
            feature_names = vectorizer.get_feature_names_out()
            
            # Get top keywords
            tfidf_scores = np.asarray(tfidf_matrix.sum(axis=0)).flatten()
            top_indices = tfidf_scores.argsort()[-top_n:][::-1]
            
            keywords = [(feature_names[i], tfidf_scores[i]) for i in top_indices]
            return keywords
        except:
            return []
    
    def extract_spacy_keywords(self, texts, top_n=50):
        """Extract keywords using spaCy (nouns, adjectives, verbs)"""
        keyword_counter = Counter()
        
        for text in tqdm(texts, desc="Extracting with spaCy", disable=True):
            if not isinstance(text, str) or len(text.strip()) == 0:
                continue
            
            # Limit text length for processing speed
            doc = nlp(text[:1000])
            
            for token in doc:
                # Extract meaningful words
                if (token.pos_ in ['NOUN', 'ADJ', 'VERB'] and 
                    not token.is_stop and 
                    len(token.text) > 2 and
                    token.is_alpha):
                    keyword_counter[token.lemma_.lower()] += 1
            
            # Extract noun chunks (phrases)
            for chunk in doc.noun_chunks:
                if len(chunk.text.split()) <= 3 and len(chunk.text) > 3:
                    keyword_counter[chunk.text.lower()] += 1
        
        return keyword_counter.most_common(top_n)
    
    def cluster_into_themes(self, keywords, bank_name):
        """
        Manually cluster keywords into themes based on domain knowledge
        
        Themes:
        1. Account Access Issues (login, password, authentication)
        2. Transaction Performance (transfer, payment, speed, slow)
        3. User Interface & Experience (UI, design, easy, difficult, navigate)
        4. Technical Issues (crash, bug, error, freeze, problem)
        5. Customer Support (support, service, help, response)
        6. Features (feature, functionality, fingerprint, biometric)
        """
        
        theme_keywords = {
            'Account Access Issues': [
                'login', 'password', 'account', 'access', 'sign', 'authentication',
                'verify', 'verification', 'otp', 'code', 'register', 'registration'
            ],
            'Transaction Performance': [
                'transfer', 'payment', 'transaction', 'send', 'money', 'balance',
                'slow', 'fast', 'speed', 'delay', 'pending', 'failed', 'fail'
            ],
            'User Interface & Experience': [
                'ui', 'interface', 'design', 'easy', 'user friendly', 'navigate',
                'navigation', 'menu', 'layout', 'screen', 'display', 'simple'
            ],
            'Technical Issues': [
                'crash', 'bug', 'error', 'freeze', 'problem', 'issue', 'glitch',
                'fix', 'broken', 'not working', 'doesnt work', 'failed'
            ],
            'Customer Support': [
                'support', 'service', 'help', 'customer', 'response', 'contact',
                'call', 'phone', 'email', 'assist', 'resolve'
            ],
            'Features & Functionality': [
                'feature', 'functionality', 'fingerprint', 'biometric', 'update',
                'new', 'add', 'improvement', 'option', 'capability'
            ]
        }
        
        # Count keywords in each theme
        theme_counts = defaultdict(list)
        
        for keyword, score in keywords:
            keyword_lower = keyword.lower()
            
            for theme, theme_words in theme_keywords.items():
                for theme_word in theme_words:
                    if theme_word in keyword_lower or keyword_lower in theme_word:
                        theme_counts[theme].append((keyword, score))
                        break
        
        # Get top themes by keyword count
        themes = {}
        for theme, kw_list in theme_counts.items():
            if len(kw_list) >= 3:  # At least 3 keywords to be a valid theme
                themes[theme] = {
                    'keywords': kw_list[:10],  # Top 10 keywords
                    'count': len(kw_list)
                }
        
        # Sort by count
        themes = dict(sorted(themes.items(), key=lambda x: x[1]['count'], reverse=True))
        
        return themes
    
    def analyze_bank(self, bank_name):
        """Extract keywords and themes for a specific bank"""
        print(f"\n{'='*70}")
        print(f"Analyzing: {bank_name}")
        print(f"{'='*70}")
        
        bank_df = self.df[self.df['bank_name'] == bank_name]
        print(f"Reviews: {len(bank_df)}")
        
        # Extract keywords using TF-IDF
        print("\nExtracting keywords with TF-IDF...")
        tfidf_keywords = self.extract_tfidf_keywords(bank_df['review_text'].tolist(), top_n=50)
        print(f"✓ Extracted {len(tfidf_keywords)} TF-IDF keywords")
        
        # Extract keywords using spaCy
        print("Extracting keywords with spaCy...")
        spacy_keywords = self.extract_spacy_keywords(bank_df['review_text'].tolist(), top_n=50)
        print(f"✓ Extracted {len(spacy_keywords)} spaCy keywords")
        
        # Combine keywords (use TF-IDF as primary)
        self.keywords_by_bank[bank_name] = {
            'tfidf': tfidf_keywords,
            'spacy': spacy_keywords
        }
        
        # Cluster into themes
        print("\nClustering keywords into themes...")
        themes = self.cluster_into_themes(tfidf_keywords, bank_name)
        self.themes_by_bank[bank_name] = themes
        
        print(f"✓ Identified {len(themes)} themes")
        
        # Display top themes
        print(f"\nTop Themes for {bank_name}:")
        for i, (theme, data) in enumerate(themes.items(), 1):
            print(f"\n  {i}. {theme} ({data['count']} related keywords)")
            top_kw = [kw for kw, _ in data['keywords'][:5]]
            print(f"     Keywords: {', '.join(top_kw)}")
    
    def analyze_all_banks(self):
        """Analyze all banks"""
        print("="*70)
        print("KEYWORD EXTRACTION AND THEMATIC ANALYSIS")
        print("="*70)
        
        banks = self.df['bank_name'].unique()
        
        for bank in banks:
            self.analyze_bank(bank)
        
        return self.keywords_by_bank, self.themes_by_bank
    
    def save_results(self):
        """Save keywords and themes to CSV"""
        # Save keywords
        keywords_data = []
        for bank, keywords_dict in self.keywords_by_bank.items():
            for keyword, score in keywords_dict['tfidf'][:30]:
                keywords_data.append({
                    'bank_name': bank,
                    'keyword': keyword,
                    'tfidf_score': score,
                    'method': 'tfidf'
                })
        
        keywords_df = pd.DataFrame(keywords_data)
        keywords_df.to_csv('../data/keywords.csv', index=False)
        print(f"\n✓ Keywords saved to: ../data/keywords.csv")
        
        # Save themes
        themes_data = []
        for bank, themes in self.themes_by_bank.items():
            for theme, data in themes.items():
                theme_keywords = ', '.join([kw for kw, _ in data['keywords'][:10]])
                themes_data.append({
                    'bank_name': bank,
                    'theme': theme,
                    'keyword_count': data['count'],
                    'top_keywords': theme_keywords
                })
        
        themes_df = pd.DataFrame(themes_data)
        themes_df.to_csv('../data/themes.csv', index=False)
        print(f"✓ Themes saved to: ../data/themes.csv")

def generate_summary(extractor):
    """Generate summary statistics"""
    print("\n" + "="*70)
    print("THEMATIC ANALYSIS SUMMARY")
    print("="*70)
    
    for bank, themes in extractor.themes_by_bank.items():
        print(f"\n{bank}:")
        print(f"  Total themes identified: {len(themes)}")
        
        if themes:
            top_theme = list(themes.keys())[0]
            print(f"  Dominant theme: {top_theme}")
    
    print("\n" + "="*70)

def main():
    """Main execution pipeline"""
    print("="*70)
    print("  KEYWORD EXTRACTION & THEMATIC ANALYSIS")
    print("  Task 2: Partial - Keywords and Themes")
    print("="*70)
    print()
    
    # Load sentiment analysis results
    print("Loading sentiment analysis data...")
    df = pd.read_csv('../data/sentiment_analysis.csv')
    print(f"✓ Loaded {len(df)} reviews\n")
    
    # Initialize extractor
    extractor = KeywordExtractor(df)
    
    # Analyze all banks
    keywords, themes = extractor.analyze_all_banks()
    
    # Generate summary
    generate_summary(extractor)
    
    # Save results
    extractor.save_results()
    
    print("\n✓✓✓ Keyword extraction and thematic analysis complete!")

if __name__ == "__main__":
    main()
