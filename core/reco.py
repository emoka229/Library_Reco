from functools import lru_cache
from collections import Counter
from math import sqrt
from typing import Tuple
from .domain import Rating, Book

def _book_genre_vector(book: Book) -> Counter:
    return Counter(book.genres)

def _user_profile(user_id: str, ratings: Tuple[Rating, ...], books_index: dict) -> Counter:
    v = Counter()
    for r in ratings:
        if r.user_id != user_id:
            continue
        bias = r.value - 3
        if bias == 0:
            continue
        book = books_index.get(r.book_id)
        if not book:
            continue
        for g in book.genres:
            v[g] += bias
    return v

def _cosine(c1: Counter, c2: Counter) -> float:
    if not c1 or not c2:
        return 0.0
    num = sum(c1[k] * c2.get(k, 0) for k in c1)
    den = sqrt(sum(v*v for v in c1.values())) * sqrt(sum(v*v for v in c2.values()))
    return num / den if den else 0.0

def recommend_for_user(user_id: str, ratings: Tuple[Rating, ...], books: Tuple[Book, ...], top_n: int = 10):
    ratings_key = tuple((r.user_id, r.book_id, r.value) for r in ratings)
    books_key = tuple((b.id, tuple(b.genres)) for b in books)

    @lru_cache(maxsize=256)
    def _inner(key):
        books_index = {b.id: b for b in books}
        profile = _user_profile(user_id, ratings, books_index)
        scores = []
        for b in books:
            bv = _book_genre_vector(b)
            score = _cosine(profile, bv)
            scores.append((b.title, score))
        scores.sort(key=lambda x: x[1], reverse=True)
        return tuple(scores[:top_n])

    return _inner((user_id, ratings_key, books_key))
