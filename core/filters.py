from typing import Callable
from .domain import Book

def by_genre(genre_id: str) -> Callable[[Book], bool]:
    def pred(book: Book) -> bool:
        return genre_id in book.genres
    return pred

def by_author(author_id: str) -> Callable[[Book], bool]:
    return lambda book: author_id in book.author_ids

def by_year_range(start: int, end: int):
    def pred(book: Book) -> bool:
        return start <= book.year <= end
    return pred
