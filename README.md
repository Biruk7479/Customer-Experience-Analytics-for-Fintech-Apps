# Customer Experience Analytics for Fintech Apps

**A Real-World Data Engineering Challenge: Scraping, Analyzing, and Visualizing Google Play Store Reviews**

## Project Overview

This project analyzes customer satisfaction with mobile banking apps by collecting and processing user reviews from the Google Play Store for three Ethiopian banks:

- **Commercial Bank of Ethiopia (CBE)**
- **Bank of Abyssinia (BOA)**
- **Dashen Bank**

As a Data Analyst at Omega Consultancy, this analysis aims to help banks improve their mobile apps to enhance customer retention and satisfaction.

## Business Objective

Omega Consultancy is supporting banks to improve their mobile apps. This project delivers:

1. Scraped user reviews from the Google Play Store
2. Sentiment analysis (positive/negative/neutral)
3. Theme extraction (e.g., "bugs", "UI", "performance")
4. Identification of satisfaction drivers and pain points
5. Cleaned data stored in PostgreSQL database
6. Actionable insights with visualizations

## Project Structure

```
Week-2/
├── data/                          # Data files (not tracked in git)
│   ├── raw_reviews.json          # Raw scraped data backup
│   ├── scraped_reviews.csv       # Initial scraped reviews
│   ├── cleaned_reviews.csv       # Preprocessed reviews
│   ├── sentiment_analysis.csv    # Reviews with sentiment scores
│   ├── keywords.csv              # Extracted keywords per bank
│   └── themes.csv                # Identified themes per bank
├── scripts/                       # Python scripts
│   ├── scrape_all_banks.py       # Main scraping script
│   ├── preprocess_data.py        # Data cleaning pipeline
│   ├── sentiment_analysis.py     # Sentiment analysis
│   └── keyword_extraction.py     # Keyword & theme extraction
├── notebooks/                     # Jupyter notebooks (for exploration)
├── tests/                         # Unit tests
├── visualizations/                # Generated plots and charts
├── .gitignore                     # Git ignore rules
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## Dataset Overview

### Data Collection
- **Source**: Google Play Store
- **Total Reviews**: 1,495+ reviews
- **Per Bank**: 495-500 reviews each
- **Date Range**: 2018-11-07 to 2025-12-01

### App Details
| Bank | App ID | Rating | Total Reviews Available |
|------|--------|--------|------------------------|
| Commercial Bank of Ethiopia | com.combanketh.mobilebanking | 3.79 | 402 |
| Bank of Abyssinia | com.boa.boaMobileBanking | 3.09 | 79 |
| Dashen Bank | com.dashen.dashensuperapp | 4.06 | 27 |

### Data Fields
- `review_id`: Unique identifier
- `review_text`: User feedback text
- `rating`: 1-5 star rating
- `review_date`: Date of review (YYYY-MM-DD)
- `thumbs_up`: Helpfulness count
- `bank_name`: Bank name
- `app_name`: Google Play app ID
- `source`: Data source (Google Play Store)
- `sentiment_label`: Positive/Negative/Neutral
- `sentiment_score`: Confidence score

## Installation & Setup

### Prerequisites
- Python 3.8+
- Virtual environment (recommended)
- Internet connection for scraping

### Installation Steps

1. **Clone the repository**
```bash
git clone git@github.com:Biruk7479/Customer-Experience-Analytics-for-Fintech-Apps.git
cd Week-2
```

2. **Create and activate virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate  # On Linux/Mac
# or
venv\Scripts\activate  # On Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Download spaCy language model**
```bash
python -m spacy download en_core_web_sm
```

## Usage

### Task 1: Data Collection and Preprocessing

#### Step 1: Scrape Reviews
```bash
cd scripts
python scrape_all_banks.py
```
This will:
- Scrape 500 reviews per bank
- Save raw data to `data/raw_reviews.json`
- Save structured data to `data/scraped_reviews.csv`

#### Step 2: Preprocess Data
```bash
python preprocess_data.py
```
This will:
- Remove duplicates
- Handle missing data
- Normalize dates
- Clean text
- Add derived features
- Save to `data/cleaned_reviews.csv`

### Task 2: Sentiment and Thematic Analysis

#### Step 3: Sentiment Analysis
```bash
python sentiment_analysis.py
```
This will:
- Apply DistilBERT sentiment analysis
- Compare with VADER and TextBlob
- Generate sentiment scores and labels
- Save to `data/sentiment_analysis.csv`

**Models Used:**
- Primary: `distilbert-base-uncased-finetuned-sst-2-english`
- Secondary: VADER, TextBlob (for comparison)

#### Step 4: Keyword Extraction & Thematic Analysis
```bash
python keyword_extraction.py
```
This will:
- Extract keywords using TF-IDF and spaCy
- Cluster keywords into themes
- Save keywords to `data/keywords.csv`
- Save themes to `data/themes.csv`

## Key Findings (Interim)

### Sentiment Distribution
- **Overall**: 64.3% Negative, 35.7% Positive
- **CBE**: 77.6% Negative, 22.4% Positive
- **BOA**: 82.0% Negative, 18.0% Positive
- **Dashen**: 66.9% Positive, 33.1% Negative

### Top Themes by Bank

**Commercial Bank of Ethiopia:**
1. Transaction Performance (6 keywords)
2. Technical Issues (6 keywords)
3. Features & Functionality (4 keywords)
4. User Interface & Experience (3 keywords)

**Bank of Abyssinia:**
1. Technical Issues (8 keywords)
2. Features & Functionality (3 keywords)
3. Transaction Performance (3 keywords)

**Dashen Bank:**
1. User Interface & Experience (6 keywords)
2. Transaction Performance (3 keywords)

### Initial Insights

**Pain Points:**
- CBE & BOA: High negative sentiment driven by technical issues
- Common complaints: App crashes, login problems, transaction failures
- BOA has the lowest rating (3.09) and highest negative sentiment

**Satisfaction Drivers:**
- Dashen Bank leads with 66.9% positive sentiment
- Users appreciate ease of use and intuitive UI
- Fast transaction processing is valued

## Data Quality Metrics

- **Data Retention**: 99.7% (1,495 out of 1,500 scraped)
- **Duplicates Removed**: 5 reviews
- **Missing Data**: <0.1%
- **Sentiment Coverage**: 100% (all reviews analyzed)
- **Model Agreement**: 43.5% (all 3 models agree), 89.6% (at least 2 agree)

## Technologies Used

### Web Scraping & Data Processing
- `google-play-scraper`: Review scraping
- `pandas`: Data manipulation
- `numpy`: Numerical operations

### NLP & Sentiment Analysis
- `transformers`: DistilBERT model
- `torch`: Deep learning backend
- `vaderSentiment`: Rule-based sentiment
- `textblob`: Lexicon-based sentiment
- `spacy`: NLP processing & keyword extraction
- `scikit-learn`: TF-IDF vectorization

### Database (Upcoming)
- `psycopg2`: PostgreSQL adapter
- `SQLAlchemy`: ORM

### Visualization (Upcoming)
- `matplotlib`: Plotting
- `seaborn`: Statistical visualizations
- `wordcloud`: Word cloud generation

## Project Timeline

- **Introduction**: Wednesday, 26 Nov 2025, 10:30 AM UTC
- **Interim Submission**: Sunday, 30 Nov 2025, 8:00 PM UTC ✅
- **Final Submission**: Tuesday, 02 Dec 2025, 8:00 PM UTC

## Interim Submission Status

### Completed (Task 1):
- ✅ Git repository setup
- ✅ Web scraping (1,495 reviews from 3 banks)
- ✅ Data preprocessing pipeline
- ✅ Clean CSV dataset generated

### Completed (Task 2 - Partial):
- ✅ Sentiment analysis with DistilBERT
- ✅ Keyword extraction with TF-IDF and spaCy
- ✅ Thematic clustering (3-5 themes per bank)

### In Progress:
- 🔄 Task 3: PostgreSQL database setup
- 🔄 Task 4: Insights, visualizations, and recommendations

## Git Workflow

### Branch Strategy
- `main`: Stable, reviewed code
- `task-1`: Data collection and preprocessing
- `task-2`: Sentiment and thematic analysis
- `task-3`: Database implementation
- `task-4`: Insights and visualization

### Commit Guidelines
- Frequent commits with meaningful messages
- Commit after completing logical chunks
- Use present tense (e.g., "Add scraping script")

## Next Steps (Towards Final Submission)

1. **Task 3: PostgreSQL Database**
   - Set up PostgreSQL database
   - Design schema (Banks and Reviews tables)
   - Insert cleaned data
   - Write verification queries

2. **Task 4: Insights & Visualization**
   - Create 3-5 visualizations
   - Generate detailed insights per scenario
   - Develop actionable recommendations
   - Prepare final report

3. **Testing & Documentation**
   - Write unit tests
   - Complete documentation
   - Final code review

## Contributors

- **Facilitators**: Kerod, Mahbubah, Filimon
- **Team Member**: Biruk (GitHub: @Biruk7479)

## Communication

- **Slack Channel**: #all-week-2
- **Office Hours**: Mon-Fri, 08:00-15:00 UTC

## References

- [Google Play Scraper](https://github.com/JoMingyu/google-play-scraper)
- [Hugging Face Transformers](https://huggingface.co/docs/transformers)
- [DistilBERT Model](https://huggingface.co/distilbert-base-uncased-finetuned-sst-2-english)
- [spaCy Documentation](https://spacy.io/usage/spacy-101)
- [PostgreSQL Tutorial](https://www.postgresqltutorial.com/)

## License

This project is for educational purposes as part of the KAIM Week 2 challenge.

---

**Last Updated**: December 2, 2025 (Interim Submission)
