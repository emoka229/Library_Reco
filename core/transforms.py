import json
from pathlib import Path
from typing import Tuple
from .domain import Author, Book, User, Rating, Tag, Genre

def load_seed(path: str):
    p = Path(path)
    j = json.loads(p.read_text(encoding="utf-8"))
    authors = tuple(Author(**a) for a in j.get("authors", []))
    books = tuple(Book(**b) for b in j.get("books", []))
    users = tuple(User(**u) for u in j.get("users", []))
    ratings = tuple(Rating(**r) for r in j.get("ratings", []))
    tags = tuple(Tag(**t) for t in j.get("tags", []))
    genres = tuple(Genre(**g) for g in j.get("genres", []))
    return {"authors": authors, "books": books, "users": users, "ratings": ratings, "tags": tags, "genres": genres}

def add_rating(ratings: Tuple[Rating, ...], new_rating: Rating) -> Tuple[Rating, ...]:
    return ratings + (new_rating,)

def avg_rating_for_book(ratings: Tuple[Rating, ...], book_id: str) -> float:
    vals = [r.value for r in ratings if r.book_id == book_id]
    if not vals:
        return 0.0
    return sum(vals) / len(vals)
