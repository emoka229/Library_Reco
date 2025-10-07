import json, random
from pathlib import Path

N_BOOKS = 300
N_AUTHORS = 80
N_USERS = 60
GENRES = [f"g{i}" for i in range(1, 26)]
TAGS = [f"t{i}" for i in range(1, 51)]

def mk_authors(n):
    return [{"id": f"a{i}", "name": f"Author {i}"} for i in range(1, n+1)]

def mk_books(n, authors):
    out = []
    for i in range(1, n+1):
        a = random.sample(authors, k=random.randint(1,2))
        genres = random.sample(GENRES, k=random.randint(1,3))
        tags = random.sample(TAGS, k=random.randint(0,4))
        out.append({
            "id": f"b{i}",
            "title": f"Book {i}",
            "author_ids": [aa["id"] for aa in a],
            "genres": genres,
            "tags": tags,
            "year": random.randint(1950, 2025)
        })
    return out

def mk_users(n):
    return [{"id": f"u{i}", "name": f"User {i}"} for i in range(1, n+1)]

def mk_ratings(books, users, m=800):
    out = []
    for _ in range(m):
        out.append({
            "user_id": random.choice(users)["id"],
            "book_id": random.choice(books)["id"],
            "value": random.randint(1,5)
        })
    return out

authors = mk_authors(N_AUTHORS)
books = mk_books(N_BOOKS, authors)
users = mk_users(N_USERS)
ratings = mk_ratings(books, users, 800)

data = {
    "authors": authors,
    "books": books,
    "users": users,
    "ratings": ratings,
    "tags": [{"id": t, "name": t, "parent_id": None} for t in TAGS],
    "genres": [{"id": g, "name": g, "parent_id": None} for g in GENRES],
}

Path("data").mkdir(exist_ok=True)
Path("data/sample_data.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print("✅ seed created in data/sample_data.json")
