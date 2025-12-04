"""
Visualization and Insights Generation Script - Task 4
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import numpy as np
import os
import warnings
warnings.filterwarnings('ignore')

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

class BankReviewVisualizer:
    def __init__(self):
        """Initialize visualizer with data"""
        print("Loading data...")
        self.sentiment_df = pd.read_csv('../data/sentiment_analysis.csv')
        self.keywords_df = pd.read_csv('../data/keywords.csv')
        self.themes_df = pd.read_csv('../data/themes.csv')
        
        # Rename columns for consistency
        self.sentiment_df.rename(columns={'review': 'review_text', 'bank': 'bank_name', 'date': 'review_date'}, inplace=True)
        self.sentiment_df['review_date'] = pd.to_datetime(self.sentiment_df['review_date'])
        
        # Create output directory
        os.makedirs('../visualizations', exist_ok=True)
        
        print(f"✓ Loaded {len(self.sentiment_df)} reviews")
        print(f"✓ Loaded {len(self.keywords_df)} keywords")
        print(f"✓ Loaded {len(self.themes_df)} themes\n")
    
    def plot_1_sentiment_distribution(self):
        """Plot 1: Sentiment Distribution by Bank"""
        fig, axes = plt.subplots(1, 2, figsize=(16, 6))
        
        # Count plot
        sentiment_counts = self.sentiment_df.groupby(['bank_name', 'sentiment_label']).size().unstack(fill_value=0)
        sentiment_counts.plot(kind='bar', ax=axes[0], color=['#e74c3c', '#f39c12', '#2ecc71'])
        axes[0].set_title('Sentiment Distribution by Bank', fontsize=16, fontweight='bold', pad=20)
        axes[0].set_xlabel('Bank', fontsize=13)
        axes[0].set_ylabel('Number of Reviews', fontsize=13)
        axes[0].legend(title='Sentiment', fontsize=11)
        axes[0].tick_params(axis='x', rotation=45)
        axes[0].grid(True, alpha=0.3, axis='y')
        
        # Percentage plot
        sentiment_pct = sentiment_counts.div(sentiment_counts.sum(axis=1), axis=0) * 100
        sentiment_pct.plot(kind='bar', stacked=True, ax=axes[1], color=['#e74c3c', '#f39c12', '#2ecc71'])
        axes[1].set_title('Sentiment Percentage Distribution', fontsize=16, fontweight='bold', pad=20)
        axes[1].set_xlabel('Bank', fontsize=13)
        axes[1].set_ylabel('Percentage (%)', fontsize=13)
        axes[1].legend(title='Sentiment', fontsize=11)
        axes[1].tick_params(axis='x', rotation=45)
        axes[1].axhline(y=50, color='black', linestyle='--', alpha=0.4)
        axes[1].grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        plt.savefig('../visualizations/01_sentiment_distribution.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Saved: 01_sentiment_distribution.png")
    
    def plot_2_rating_distribution(self):
        """Plot 2: Rating Distribution Analysis"""
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        
        # Rating counts by bank
        for bank in self.sentiment_df['bank_name'].unique():
            bank_data = self.sentiment_df[self.sentiment_df['bank_name'] == bank]
            rating_counts = bank_data['rating'].value_counts().sort_index()
            axes[0, 0].plot(rating_counts.index, rating_counts.values, marker='o', linewidth=2.5, markersize=10, label=bank)
        
        axes[0, 0].set_title('Rating Distribution by Bank', fontsize=16, fontweight='bold', pad=20)
        axes[0, 0].set_xlabel('Rating (Stars)', fontsize=13)
        axes[0, 0].set_ylabel('Number of Reviews', fontsize=13)
        axes[0, 0].legend(fontsize=10)
        axes[0, 0].grid(True, alpha=0.3)
        axes[0, 0].set_xticks([1, 2, 3, 4, 5])
        
        # Average rating comparison
        avg_rating = self.sentiment_df.groupby('bank_name')['rating'].mean().sort_values(ascending=True)
        colors = ['#2ecc71' if x >= 4 else '#f39c12' if x >= 3 else '#e74c3c' for x in avg_rating]
        bars = axes[0, 1].barh(avg_rating.index, avg_rating.values, color=colors, edgecolor='black')
        axes[0, 1].set_title('Average Rating Comparison', fontsize=16, fontweight='bold', pad=20)
        axes[0, 1].set_xlabel('Average Rating (Stars)', fontsize=13)
        axes[0, 1].set_ylabel('Bank', fontsize=13)
        axes[0, 1].axvline(x=3.5, color='gray', linestyle='--', alpha=0.5, linewidth=2)
        axes[0, 1].set_xlim(0, 5)
        
        for i, (bar, v) in enumerate(zip(bars, avg_rating)):
            axes[0, 1].text(v + 0.1, i, f'{v:.2f}', va='center', fontsize=11, fontweight='bold')
        
        # Rating distribution pie chart
        rating_dist = self.sentiment_df['rating'].value_counts().sort_index()
        colors_pie = ['#e74c3c', '#f39c12', '#f1c40f', '#2ecc71', '#27ae60']
        axes[1, 0].pie(rating_dist.values, labels=[f'{int(r)} ★' for r in rating_dist.index], autopct='%1.1f%%', colors=colors_pie, startangle=90)
        axes[1, 0].set_title('Overall Rating Distribution', fontsize=16, fontweight='bold', pad=20)
        
        # Sentiment vs Rating heatmap
        pivot_data = self.sentiment_df.groupby(['sentiment_label', 'rating']).size().unstack(fill_value=0)
        sns.heatmap(pivot_data, annot=True, fmt='d', cmap='YlOrRd', ax=axes[1, 1], cbar_kws={'label': 'Number of Reviews'}, linewidths=0.5)
        axes[1, 1].set_title('Sentiment vs Rating Correlation', fontsize=16, fontweight='bold', pad=20)
        axes[1, 1].set_xlabel('Rating (Stars)', fontsize=13)
        axes[1, 1].set_ylabel('Sentiment', fontsize=13)
        
        plt.tight_layout()
        plt.savefig('../visualizations/02_rating_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Saved: 02_rating_analysis.png")
    
    def plot_3_temporal_trends(self):
        """Plot 3: Temporal Trends"""
        fig, axes = plt.subplots(2, 1, figsize=(16, 10))
        
        # Add year_month column
        self.sentiment_df['year_month'] = self.sentiment_df['review_date'].dt.to_period('M')
        
        # Monthly rating trends
        for bank in self.sentiment_df['bank_name'].unique():
            bank_data = self.sentiment_df[self.sentiment_df['bank_name'] == bank]
            monthly_avg = bank_data.groupby('year_month')['rating'].mean()
            if len(monthly_avg) > 30:
                monthly_avg = monthly_avg.iloc[::2]
            axes[0].plot(monthly_avg.index.astype(str), monthly_avg.values, marker='o', linewidth=2.5, markersize=8, label=bank, alpha=0.8)
        
        axes[0].set_title('Average Rating Trends Over Time', fontsize=16, fontweight='bold', pad=20)
        axes[0].set_xlabel('Time Period', fontsize=13)
        axes[0].set_ylabel('Average Rating', fontsize=13)
        axes[0].legend(fontsize=11)
        axes[0].grid(True, alpha=0.3)
        axes[0].tick_params(axis='x', rotation=45, labelsize=10)
        
        labels = axes[0].get_xticklabels()
        if len(labels) > 15:
            for i, label in enumerate(labels):
                if i % 3 != 0:
                    label.set_visible(False)
        
        # Monthly sentiment score trends
        for bank in self.sentiment_df['bank_name'].unique():
            bank_data = self.sentiment_df[self.sentiment_df['bank_name'] == bank]
            monthly_sentiment = bank_data.groupby('year_month')['distilbert_score'].mean()
            if len(monthly_sentiment) > 30:
                monthly_sentiment = monthly_sentiment.iloc[::2]
            axes[1].plot(monthly_sentiment.index.astype(str), monthly_sentiment.values, marker='s', linewidth=2.5, markersize=8, label=bank, alpha=0.8)
        
        axes[1].set_title('Sentiment Score Trends Over Time', fontsize=16, fontweight='bold', pad=20)
        axes[1].set_xlabel('Time Period', fontsize=13)
        axes[1].set_ylabel('Average Sentiment Score', fontsize=13)
        axes[1].legend(fontsize=11)
        axes[1].axhline(y=0.5, color='black', linestyle='--', alpha=0.4, linewidth=1.5, label='Neutral (0.5)')
        axes[1].grid(True, alpha=0.3)
        axes[1].tick_params(axis='x', rotation=45, labelsize=10)
        
        labels = axes[1].get_xticklabels()
        if len(labels) > 15:
            for i, label in enumerate(labels):
                if i % 3 != 0:
                    label.set_visible(False)
        
        plt.tight_layout()
        plt.savefig('../visualizations/03_temporal_trends.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Saved: 03_temporal_trends.png")
    
    def plot_4_wordclouds(self):
        """Plot 4: Word Clouds by Bank"""
        fig, axes = plt.subplots(1, 3, figsize=(20, 6))
        
        banks = self.sentiment_df['bank_name'].unique()
        for idx, bank in enumerate(banks):
            bank_reviews = self.sentiment_df[self.sentiment_df['bank_name'] == bank]['review_text']
            all_text = ' '.join(bank_reviews.astype(str))
            
            wordcloud = WordCloud(width=1200, height=600, background_color='white', colormap='viridis', max_words=150, relative_scaling=0.5, min_font_size=10, collocations=False).generate(all_text)
            
            axes[idx].imshow(wordcloud, interpolation='bilinear')
            axes[idx].set_title(f'{bank}\\nMost Frequent Words', fontsize=14, fontweight='bold', pad=10)
            axes[idx].axis('off')
        
        plt.tight_layout()
        plt.savefig('../visualizations/04_wordclouds.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✓ Saved: 04_wordclouds.png")
    
    def generate_all_visualizations(self):
        """Generate all visualizations"""
        print("\n" + "="*70)
        print("GENERATING VISUALIZATIONS - TASK 4")
        print("="*70 + "\n")
        
        self.plot_1_sentiment_distribution()
        self.plot_2_rating_distribution()
        self.plot_3_temporal_trends()
        self.plot_4_wordclouds()
        
        print("\n" + "="*70)
        print("✓✓✓ VISUALIZATIONS GENERATED!")
        print("="*70)

if __name__ == '__main__':
    visualizer = BankReviewVisualizer()
    visualizer.generate_all_visualizations()
