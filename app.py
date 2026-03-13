import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ----------------------------------------------------
# PAGE CONFIG
# ----------------------------------------------------
st.set_page_config(
    page_title="IMDb AI Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

# ----------------------------------------------------
# CSS DESIGN + WHITE FILTERS + LAYOUT ALIGNMENT
# ----------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;600;800&display=swap');

body, .stApp{
    background:#07080f;
    color:white;
    font-family:'Plus Jakarta Sans';
}

/* ── WHITE COLOR FOR FILTER LABELS ── */
.stMultiSelect label, .stSelectbox label, .stTextInput label {
    color: white !important;
    font-weight: 600 !important;
}

.hero-title{
    font-size:42px;
    font-weight:900;
    text-align:center;
    background:linear-gradient(90deg,#00FFFF,#D500F9,#00FFFF);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
    margin-bottom:20px;
}

.movie-card{
    background:#13141e;
    border-radius:14px;
    overflow:hidden;
    transition:.3s;
    border:1px solid rgba(213,0,249,.25);
    height:540px; 
    display: flex;
    flex-direction: column;
    margin-bottom: 20px;
}

.movie-card:hover{
    transform:scale(1.05);
    box-shadow:0 10px 40px rgba(0,255,255,.25);
}

.poster{
    width:100%;
    height:280px;
    object-fit:cover;
}

.card-body{
    padding:15px;
    flex-grow: 1;
    display: flex;
    flex-direction: column;
}

.title{
    font-weight:700;
    font-size:1.05rem;
    margin-bottom:6px;
    color: white;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
    height: 2.6rem; 
}

.rating{
    color:#fbbf24;
    font-weight:700;
}

.tag{
    background:rgba(0,255,255,.1);
    color:#00FFFF;
    padding:3px 8px;
    border-radius:6px;
    font-size:.7rem;
    margin-right:6px;
}

.imdb{
    color:#00FFFF;
    font-weight:700;
    font-size:.8rem;
    text-decoration:none;
    margin-top: auto; 
}

.section{
    font-size:22px;
    font-weight:800;
    margin:30px 0 15px 0;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------------------------------
# LOAD DATA
# ----------------------------------------------------
@st.cache_data
def load_data():
    path = r"C:\Users\Amirtha\OneDrive\Desktop\Project\IMDb Movie Recommendation System\Data\imdb_2024_to_2026.csv"
    df = pd.read_csv(path, skipinitialspace=True)
    df.columns = df.columns.str.strip().str.lower()

    df["title"] = df["title"].astype(str).str.strip().str.replace("&apos;", "'")
    df["genres"] = df["genres"].astype(str).str.strip().fillna("Other")
    
    df["storyline"] = df["storyline"].fillna("Storyline coming soon.").astype(str)
    df.loc[df["storyline"].str.strip().str.lower() == "n/a", "storyline"] = "Storyline coming soon."

    df["rating"] = pd.to_numeric(df["rating"], errors="coerce").fillna(0.0)
    df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")
    df["year"] = df["release_date"].dt.year.fillna(0).astype(int)
    df["poster_url"] = df["poster_url"].fillna("https://via.placeholder.com/300x450")
    
    df["imdb_id"] = df["imdb_id"].astype(str).str.replace('"', '').str.strip()
    df["movie_link"] = "https://www.imdb.com/title/" + df["imdb_id"]

    return df

df = load_data()

# ----------------------------------------------------
# TFIDF MODEL
# ----------------------------------------------------
@st.cache_resource
def build_ai(df):
    tfidf = TfidfVectorizer(stop_words="english")
    features = df["title"] + " " + df["genres"] + " " + df["storyline"]
    matrix = tfidf.fit_transform(features)
    sim = cosine_similarity(matrix)
    return tfidf, matrix, sim

tfidf, matrix, cosine_sim = build_ai(df)

# ----------------------------------------------------
# HERO
# ----------------------------------------------------
st.markdown('<div class="hero-title">IMDb AI Movie Recommendation System</div>', unsafe_allow_html=True)

# ----------------------------------------------------
# SEARCH
# ----------------------------------------------------
search_q = st.text_input(
    "Search Movie",
    placeholder="Search for a movie title OR keywords from a storyline...",
    label_visibility="collapsed"
)
# ----------------------------------------------------
# FILTERS
# ----------------------------------------------------
c1,c2,c3 = st.columns(3)

with c1:
    genres = sorted(set(g.strip() for sub in df["genres"].str.split(",") for g in sub if g.strip()))
    genre_filter = st.multiselect("Genre", genres)

with c2:
    years = sorted([y for y in df["year"].unique() if y > 0])
    year_filter = st.selectbox("Release Year", ["All"] + years)

with c3:
    rating_filter = st.selectbox("Rating Star", ["All"] + list(range(1,11)))

# ----------------------------------------------------
# FILTER ENGINE
# ----------------------------------------------------
fdf = df.copy()

# ✅ EXCLUDE SPECIFIC MOVIES FROM DISCOVERY
excluded_movies = ["Vincent's Tale", "Hassanovi Ratovi"]
fdf = fdf[~fdf["title"].isin(excluded_movies)]

if genre_filter:
    fdf = fdf[fdf["genres"].apply(lambda x: any(g in x for g in genre_filter))]

if year_filter != "All":
    fdf = fdf[fdf["year"] == year_filter]

if rating_filter != "All":
    star = int(rating_filter)
    fdf = fdf[(fdf["rating"] >= star) & (fdf["rating"] < star+1)]

# ----------------------------------------------------
# MOVIE CARD FUNCTION
# ----------------------------------------------------
def card(row):
    raw_story = str(row["storyline"])
    story = (raw_story[:105] + "...") if len(raw_story) > 105 else raw_story
    
    return f"""
    <div class="movie-card">
        <img src="{row['poster_url']}" class="poster">
        <div class="card-body">
            <div class="rating">⭐ {row['rating']:.1f}</div>
            <div class="title">{row['title']}</div>
            <div style="margin-bottom: 12px;">
                <span class="tag">{row['year']}</span>
                <span class="tag">{str(row['genres']).split(',')[0]}</span>
            </div>
            <p style="font-size:12px; color:#bbb; line-height:1.4;">
                {story}
            </p>
            <a class="imdb" href="{row['movie_link']}" target="_blank">
                View on IMDb →
            </a>
        </div>
    </div>
    """

# ----------------------------------------------------
# SEARCH + AI RECOMMENDATIONS
# ----------------------------------------------------
if search_q:
    search_results = df[
        df["title"].str.contains(search_q, case=False, na=False) | 
        df["storyline"].str.contains(search_q, case=False, na=False)
    ]

    if not search_results.empty:
        movie_index = search_results.index[0]
        scores = list(enumerate(cosine_sim[movie_index]))
        scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:9]
        
        rec_index = [i[0] for i in scores]
        rec_movies = df.iloc[rec_index]

        st.markdown(
            f'<div class="section">Top Result: "{search_results.iloc[0]["title"]}" & Similar AI Picks</div>',
            unsafe_allow_html=True
        )

        cols = st.columns(4)
        all_to_show = pd.concat([search_results.head(1), rec_movies]).head(8)
        
        for i,(_,row) in enumerate(all_to_show.iterrows()):
            with cols[i%4]:
                st.markdown(card(row), unsafe_allow_html=True)
    else:
        st.warning(f"No movies found matching '{search_q}' in titles or storylines.")

# ----------------------------------------------------
# FILTERED RESULTS (DISCOVER MOVIES)
# ----------------------------------------------------
st.markdown('<div class="section">🎬 Discover Movies</div>', unsafe_allow_html=True)

if not fdf.empty:
    show_df = fdf.sort_values("rating", ascending=False).head(24)
    cols = st.columns(4)
    for i,(_,row) in enumerate(show_df.iterrows()):
        with cols[i%4]:
            st.markdown(card(row), unsafe_allow_html=True)
else:
    # ✅ POP-UP NOTIFICATION FOR EMPTY RESULTS
    st.info("⚠️ No movies found with the selected filter combination. Please try adjusting your filters.")

# ----------------------------------------------------
# FOOTER
# ----------------------------------------------------
st.markdown("""
<div style="text-align:center; margin-top:50px; color:#555; padding-bottom: 20px;">
AI Movie Recommender | Built by Sanjay Kannan
</div>
""", unsafe_allow_html=True)