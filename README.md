
# 🎬 IMDb Movie Recommendation System Using Storylines

An AI-powered movie recommendation system that suggests movies based on storyline similarity using Natural Language Processing (NLP).

This project scrapes movie data from IMDb, processes storyline text using TF‑IDF, and recommends similar movies using Cosine Similarity. The final system is deployed as an interactive Streamlit web application where users can search for movies or input a storyline to get recommendations.

---

# 🚀 Project Overview

This project builds a **content‑based movie recommender system** using movie storylines.

Workflow:

1. Web Scraping movie data from IMDb using Selenium  
2. Data Cleaning & NLP preprocessing of movie storylines  
3. Feature extraction using TF‑IDF vectorization  
4. Similarity calculation using Cosine Similarity  
5. Interactive recommendation system built with Streamlit  

Users can input a **movie title or storyline**, and the system returns the **most similar movies based on storyline similarity**.

---

# 📂 Project Structure

```
IMDb Movie Recommendation System
│
├── .venv/
│
├── Data/
│   ├── imdb_2024_to_2026.csv
│   ├── eda_analysis.png
│   ├── similarity_analysis.png
│   ├── similarity_heatmap.png
│   └── wordcloud.png
│
├── Models/
│   ├── cosine_similarity.pkl
│   ├── tfidf_vectorizer.pkl
│   └── processed_movies.csv
│
├── Notebooks/
│   └── imdb.ipynb
│
├── app.py
├── imdb_scraper.py
│
├── requirements.txt
└── README.md
```

---

# ⚙️ Tech Stack

## Programming Language
Python

## Libraries & Tools

| Category | Tools |
|--------|------|
| Web Scraping | Selenium, WebDriver Manager |
| Data Processing | Pandas, NumPy |
| NLP | NLTK, Scikit‑learn |
| ML Algorithms | TF‑IDF, Cosine Similarity |
| Visualization | Matplotlib, Seaborn, WordCloud |
| Web App | Streamlit |
| Image Handling | Pillow |

---

# 📊 Dataset

Dataset contains IMDb movies (2024‑2026).

Columns include:

| Column | Description |
|------|-------------|
| title | Movie title |
| storyline | Movie plot summary |
| genres | Movie genres |
| rating | IMDb rating |
| poster_url | Poster image |
| imdb_id | IMDb movie ID |
| release_date | Movie release date |

Dataset file:

```
Data/imdb_2024_to_2026.csv
```

---

# 🧠 Machine Learning Approach

## 1️⃣ Text Preprocessing

Movie storylines are cleaned using NLP techniques:

- Lowercasing
- Removing stopwords
- Removing punctuation
- Tokenization

---

## 2️⃣ TF‑IDF Vectorization

Storyline text is converted into numerical vectors using:

```
TF‑IDF Vectorizer
```

This captures the importance of words within movie plots.

---

## 3️⃣ Cosine Similarity

Movie similarity is calculated using:

```
Cosine Similarity
```

Movies with the highest similarity scores are recommended.

---

# 💡 Features

✔ Movie recommendation based on storyline  
✔ Search movies by title  
✔ AI similarity engine using NLP  
✔ Interactive Streamlit interface  
✔ Movie poster display  
✔ IMDb direct link  
✔ Genre / Year / Rating filters  
✔ Data visualizations

---

# 🖥️ Streamlit Web Application

The Streamlit interface allows users to:

- Search movies
- Filter by genre, year, and rating
- Get AI recommendations
- View movie posters
- Open movie pages directly on IMDb

---

# 🛠️ Installation

## 1️⃣ Clone Repository

```
git clone https://github.com/yourusername/imdb-movie-recommendation-system.git
cd imdb-movie-recommendation-system
```

## 2️⃣ Create Virtual Environment

```
python -m venv .venv
```

Activate environment:

Windows

```
.venv\Scripts\activate
```

Mac/Linux

```
source .venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

# ▶️ Run the Application

Start the Streamlit app:

```
streamlit run app.py
```

Open in browser:

```
http://localhost:8501
```

---

# 📦 Requirements

```
pandas
numpy
selenium
webdriver-manager
nltk
scikit-learn
streamlit
matplotlib
seaborn
wordcloud
notebook
ipykernel
Pillow
```

---

# 📈 Data Visualization

Exploratory Data Analysis visualizations include:

- Word Cloud
- Similarity Heatmap
- Genre Distribution
- Rating Analysis

Located in:

```
Data/
```

---

# 📌 Future Improvements

- Deep learning recommendation models
- BERT semantic similarity
- Movie trailer integration
- Personalized recommendations
- Netflix‑style UI

---

# 👨‍💻 Author

Sanjay Kannan
IMDb Movie Recommendation System using NLP and Machine Learning


