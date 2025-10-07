import streamlit as st
from pathlib import Path
from core.transforms import load_seed, avg_rating_for_book
from core.filters import by_genre
from core.reco import recommend_for_user

DATA_PATH = Path("data/sample_data.json")

st.set_page_config(page_title="Library Recommender", layout="wide")
menu = st.sidebar.radio("Menu", ["Overview", "Data", "Filter", "Recommendations", "About"])

@st.cache_data
def load_all():
    return load_seed(str(DATA_PATH))

data = load_all()

if menu == "Overview":
    st.title("📚 Library Overview")
    st.write(f"Books: {len(data['books'])}")
    st.write(f"Authors: {len(data['authors'])}")
    st.write(f"Users: {len(data['users'])}")
    avg = sum(avg_rating_for_book(data["ratings"], b.id) for b in data["books"]) / (len(data["books"]) or 1)
    st.write(f"Average rating across catalog: {avg:.2f}")

elif menu == "Data":
    st.title("Dataset preview")
    if st.button("Show sample books"):
        st.json([b.title for b in data["books"][:20]])

elif menu == "Filter":
    st.title("Filter Books by Genre")
    gid = st.text_input("Genre ID (e.g. g1, g2)")
    if gid:
        pred = by_genre(gid)
        filtered = [b.title for b in data["books"] if pred(b)]
        st.write(f"Found {len(filtered)} books")
        st.write(filtered[:50])

elif menu == "Recommendations":
    st.title("Recommendations")
    user_id = st.selectbox("Select user", [u.id for u in data["users"]])
    top_n = st.slider("Top N", 5, 20, 10)
    if st.button("Get Recommendations"):
        recs = recommend_for_user(user_id, data["ratings"], data["books"], top_n=top_n)
        st.write("Recommended books:")
        st.write(recs)

else:
    st.title("About")
    st.markdown("Demo: Library recommender system using functional programming principles.")
