# Multi-Project Repository

This repository contains various scripting and automation projects.

## Projects

### 1. Web Scraping
**Directory:** `Web_Scraping/`

A Python-based Amazon product scraper. It is designed to extract key product details such as:
- Product Title
- Price
- User Ratings
- Review Counts
- Availability Status

The script reads a list of target URLs and outputs the scraped data into a CSV file.

### 2. Movie Recommendation
**Directory:** `Movie_Recommendation/`

A movie recommendation system based on Collaborative Filtering using K-Nearest Neighbors (KNN).

**Features:**
- Uses the MovieLens dataset (`ratings.csv`).
- Implements a cosine similarity metric to find similar movies.
- Recommendations are generated based on user rating patterns.

**Key Dependencies:**
- `numpy`
- `pandas`
- `sklearn`
- `scipy`

### 3. Language Translation
**Directory:** `Language_translation/`

A command-line language translator tool utilizing the Google Translate API.

**Features:**
- Auto-detects source language.
- Translates text to a specified target language.
- Provides pronunciation for translated text.
- Simple interactive command-line interface.

**Key Dependencies:**
- `googletrans`
