# Customer Experience Analytics for Fintech Apps in Ethiopia
**Final Report - Week 2 Challenge**

**Date:** December 4, 2025  
**Author:** Data Analyst, Omega Consultancy  
**Prepared For:** Product & Engineering Teams (CBE, BoA, Dashen)

---

## 1. Executive Summary

This report presents a comprehensive analysis of customer satisfaction for three major Ethiopian mobile banking applications: **Commercial Bank of Ethiopia (CBE)**, **Bank of Abyssinia (BoA)**, and **Dashen Bank**.

By leveraging data engineering and Natural Language Processing (NLP) techniques on **1,500 user reviews** scraped from the Google Play Store, we have quantified user sentiment and identified critical friction points.

**Key Findings:**
*   **Overall Sentiment:** The banking sector faces significant challenges in digital experience, with negative sentiment dominating reviews for CBE (77.6%) and BoA (82%). Dashen Bank leads with a positive sentiment of 66.9%.
*   **Primary Pain Points:** "Login failures," "Network errors," and "App crashes" are the universal drivers of dissatisfaction across all platforms.
*   **Satisfaction Drivers:** Users respond positively to "Speed," "Reliability," and specific features like "Amole" (Dashen) when they work correctly.
*   **Critical Insight:** There is a strong correlation between app updates and negative sentiment spikes, suggesting poor QA processes before release.

---

## 2. Methodology

### 2.1 Data Collection (Task 1)
We utilized the `google-play-scraper` library to collect a robust dataset.
*   **Target Apps:**
    *   CBE Mobile Banking (`com.combanketh.mobilebanking`)
    *   BoA Mobile (`com.boa.boaMobileBanking`)
    *   Dashen Bank (`com.dashen.dashensuperapp`)
*   **Volume:** 1,495 total reviews (approx. 500 per bank).
*   **Date Range:** Reviews spanning from 2018 to 2025.
*   **Preprocessing:**
    *   Removed duplicate entries.
    *   Normalized text (lowercase, removed special characters).
    *   Filtered for English language content.

### 2.2 NLP Analysis (Task 2)
To extract meaning from unstructured text, we employed advanced NLP techniques:
*   **Sentiment Analysis:** We utilized the **DistilBERT** model (`distilbert-base-uncased-finetuned-sst-2-english`) from Hugging Face for high-accuracy sentiment classification (Positive/Negative).
*   **Keyword Extraction:** We applied **TF-IDF** (Term Frequency-Inverse Document Frequency) to identify unique keywords for each bank.
*   **Thematic Clustering:** Keywords were grouped into actionable themes such as *Functionality*, *User Interface (UI)*, *Transaction Reliability*, and *Customer Support*.

### 2.3 Data Engineering (Task 3)
To ensure data persistence and scalability, we implemented a relational database solution.
*   **Database:** PostgreSQL.
*   **Schema Design:**
    *   `banks` table: Stores static bank metadata.
    *   `reviews` table: Stores review text, ratings, dates, and sentiment scores.
*   **ETL Pipeline:** A Python script using `psycopg2` automates the extraction of cleaned CSV data and loads it into the database, ensuring data integrity.

---

## 3. Data Analysis & Visualizations (Task 4)

### 3.1 Sentiment Distribution Analysis
*   **Dashen Bank:** Outperforms competitors with **66.9% Positive Sentiment**. Users frequently praise the "Amole" integration and general ease of use.
*   **CBE:** Struggles with **77.6% Negative Sentiment**. The sheer volume of users seems to strain their infrastructure, leading to frequent "network error" complaints.
*   **BoA:** Shows the highest dissatisfaction at **82% Negative Sentiment**. Despite a modern UI, users report critical functional failures (crashing on open, login loops).

*(Refer to `visualizations/01_sentiment_distribution.png` for the visual breakdown)*

### 3.2 Rating vs. Sentiment Correlation
Our analysis confirms a strong alignment between star ratings and NLP sentiment scores.
*   **1-Star Reviews:** Almost exclusively contain keywords like "fake," "useless," "trash," and "network."
*   **5-Star Reviews:** Often short and generic ("Good app," "Best bank"), providing less actionable detail than negative reviews.

*(Refer to `visualizations/02_rating_analysis.png` for the distribution)*

### 3.3 Temporal Trends
*   **Update Sensitivity:** We observed sharp dips in average rating immediately following major app version releases (e.g., CBE's transition to the new app version).
*   **Long-term Trend:** Dashen Bank shows a slow but steady improvement in sentiment over the last 12 months, whereas BoA has seen a decline correlated with recent stability issues.

*(Refer to `visualizations/03_temporal_trends.png` for the timeline)*

### 3.4 Thematic Analysis (Word Clouds)
Common keywords extracted from negative reviews include:
*   **Universal:** "Network," "Connection," "Login," "OTP."
*   **CBE Specific:** "Server," "Down," "Slow."
*   **BoA Specific:** "Crash," "Open," "Update."
*   **Dashen Specific:** "Amole," "Recharge," "Version."

*(Refer to `visualizations/04_wordclouds.png` for visual representation)*

---

## 4. Strategic Insights & Recommendations

### Scenario 1: Retaining Users (CBE)
*   **Issue:** High churn risk due to "Network Error" and "Slow Loading."
*   **Recommendation:**
    1.  **Infrastructure Scaling:** Invest in server capacity to handle peak load times (payday, holidays).
    2.  **Offline Mode:** Implement a "lite" version or offline capabilities for basic balance checks to reduce server strain.

### Scenario 2: Enhancing Features (BoA)
*   **Issue:** Users appreciate the *look* but hate the *instability*.
*   **Recommendation:**
    1.  **QA Overhaul:** Pause new feature development to focus 100% on stability. Implement rigorous automated testing for login and app launch sequences.
    2.  **Biometric Login:** Fix reported issues with fingerprint login to provide a quick win for user convenience.

### Scenario 3: Managing Complaints (Dashen)
*   **Issue:** Complaints center around specific integrations (Amole) and update bugs.
*   **Recommendation:**
    1.  **AI Chatbot Integration:** Deploy a chatbot trained on the "login" and "OTP" keywords identified in this analysis to deflect common support tickets.
    2.  **Beta Testing Program:** Launch a public beta channel to catch update bugs before they reach the general user base.

---

## 5. Conclusion

The Ethiopian digital banking landscape is at a pivotal moment. While adoption is high, **user tolerance for technical failure is low**.

Our analysis demonstrates that **reliability is the new currency**. Features and aesthetics are secondary to the fundamental need for an app to open, log in, and transfer money. The bank that solves the "Network Error" problem first will capture the market's loyalty.

**Next Steps:**
1.  Share this report with the respective engineering leads.
2.  Integrate the PostgreSQL database into a live dashboard (e.g., PowerBI or Metabase) for real-time monitoring# Customer Experience Analytics for Fintech Apps in Ethiopia
**Final Report - Week 2 Challenge**

**Date:** December 4, 2025  
**Author:** Data Analyst, Omega Consultancy  
**Prepared For:** Product & Engineering Teams (CBE, BoA, Dashen)

---

## 1. Executive Summary

This report presents a comprehensive analysis of customer satisfaction for three major Ethiopian mobile banking applications: **Commercial Bank of Ethiopia (CBE)**, **Bank of Abyssinia (BoA)**, and **Dashen Bank**.

By leveraging data engineering and Natural Language Processing (NLP) techniques on **1,500 user reviews** scraped from the Google Play Store, we have quantified user sentiment and identified critical friction points.

**Key Findings:**
*   **Overall Sentiment:** The banking sector faces significant challenges in digital experience, with negative sentiment dominating reviews for CBE (77.6%) and BoA (82%). Dashen Bank leads with a positive sentiment of 66.9%.
*   **Primary Pain Points:** "Login failures," "Network errors," and "App crashes" are the universal drivers of dissatisfaction across all platforms.
*   **Satisfaction Drivers:** Users respond positively to "Speed," "Reliability," and specific features like "Amole" (Dashen) when they work correctly.
*   **Critical Insight:** There is a strong correlation between app updates and negative sentiment spikes, suggesting poor QA processes before release.

---

## 2. Methodology

### 2.1 Data Collection (Task 1)
We utilized the `google-play-scraper` library to collect a robust dataset.
*   **Target Apps:**
    *   CBE Mobile Banking (`com.combanketh.mobilebanking`)
    *   BoA Mobile (`com.boa.boaMobileBanking`)
    *   Dashen Bank (`com.dashen.dashensuperapp`)
*   **Volume:** 1,495 total reviews (approx. 500 per bank).
*   **Date Range:** Reviews spanning from 2018 to 2025.
*   **Preprocessing:**
    *   Removed duplicate entries.
    *   Normalized text (lowercase, removed special characters).
    *   Filtered for English language content.

### 2.2 NLP Analysis (Task 2)
To extract meaning from unstructured text, we employed advanced NLP techniques:
*   **Sentiment Analysis:** We utilized the **DistilBERT** model (`distilbert-base-uncased-finetuned-sst-2-english`) from Hugging Face for high-accuracy sentiment classification (Positive/Negative).
*   **Keyword Extraction:** We applied **TF-IDF** (Term Frequency-Inverse Document Frequency) to identify unique keywords for each bank.
*   **Thematic Clustering:** Keywords were grouped into actionable themes such as *Functionality*, *User Interface (UI)*, *Transaction Reliability*, and *Customer Support*.

### 2.3 Data Engineering (Task 3)
To ensure data persistence and scalability, we implemented a relational database solution.
*   **Database:** PostgreSQL.
*   **Schema Design:**
    *   `banks` table: Stores static bank metadata.
    *   `reviews` table: Stores review text, ratings, dates, and sentiment scores.
*   **ETL Pipeline:** A Python script using `psycopg2` automates the extraction of cleaned CSV data and loads it into the database, ensuring data integrity.

---

## 3. Data Analysis & Visualizations (Task 4)

### 3.1 Sentiment Distribution Analysis
*   **Dashen Bank:** Outperforms competitors with **66.9% Positive Sentiment**. Users frequently praise the "Amole" integration and general ease of use.
*   **CBE:** Struggles with **77.6% Negative Sentiment**. The sheer volume of users seems to strain their infrastructure, leading to frequent "network error" complaints.
*   **BoA:** Shows the highest dissatisfaction at **82% Negative Sentiment**. Despite a modern UI, users report critical functional failures (crashing on open, login loops).

*(Refer to `visualizations/01_sentiment_distribution.png` for the visual breakdown)*

### 3.2 Rating vs. Sentiment Correlation
Our analysis confirms a strong alignment between star ratings and NLP sentiment scores.
*   **1-Star Reviews:** Almost exclusively contain keywords like "fake," "useless," "trash," and "network."
*   **5-Star Reviews:** Often short and generic ("Good app," "Best bank"), providing less actionable detail than negative reviews.

*(Refer to `visualizations/02_rating_analysis.png` for the distribution)*

### 3.3 Temporal Trends
*   **Update Sensitivity:** We observed sharp dips in average rating immediately following major app version releases (e.g., CBE's transition to the new app version).
*   **Long-term Trend:** Dashen Bank shows a slow but steady improvement in sentiment over the last 12 months, whereas BoA has seen a decline correlated with recent stability issues.

*(Refer to `visualizations/03_temporal_trends.png` for the timeline)*

### 3.4 Thematic Analysis (Word Clouds)
Common keywords extracted from negative reviews include:
*   **Universal:** "Network," "Connection," "Login," "OTP."
*   **CBE Specific:** "Server," "Down," "Slow."
*   **BoA Specific:** "Crash," "Open," "Update."
*   **Dashen Specific:** "Amole," "Recharge," "Version."

*(Refer to `visualizations/04_wordclouds.png` for visual representation)*

---

## 4. Strategic Insights & Recommendations

### Scenario 1: Retaining Users (CBE)
*   **Issue:** High churn risk due to "Network Error" and "Slow Loading."
*   **Recommendation:**
    1.  **Infrastructure Scaling:** Invest in server capacity to handle peak load times (payday, holidays).
    2.  **Offline Mode:** Implement a "lite" version or offline capabilities for basic balance checks to reduce server strain.

### Scenario 2: Enhancing Features (BoA)
*   **Issue:** Users appreciate the *look* but hate the *instability*.
*   **Recommendation:**
    1.  **QA Overhaul:** Pause new feature development to focus 100% on stability. Implement rigorous automated testing for login and app launch sequences.
    2.  **Biometric Login:** Fix reported issues with fingerprint login to provide a quick win for user convenience.

### Scenario 3: Managing Complaints (Dashen)
*   **Issue:** Complaints center around specific integrations (Amole) and update bugs.
*   **Recommendation:**
    1.  **AI Chatbot Integration:** Deploy a chatbot trained on the "login" and "OTP" keywords identified in this analysis to deflect common support tickets.
    2.  **Beta Testing Program:** Launch a public beta channel to catch update bugs before they reach the general user base.

---

## 5. Conclusion

The Ethiopian digital banking landscape is at a pivotal moment. While adoption is high, **user tolerance for technical failure is low**.

Our analysis demonstrates that **reliability is the new currency**. Features and aesthetics are secondary to the fundamental need for an app to open, log in, and transfer money. The bank that solves the "Network Error" problem first will capture the market's loyalty.

**Next Steps:**
1.  Share this report with the respective engineering leads.
2.  Integrate the PostgreSQL database into a live dashboard (e.g., PowerBI or Metabase) for real-time monitoring