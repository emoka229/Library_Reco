from dataclasses import dataclass
from typing import Tuple, Optional

@dataclass(frozen=True)
class Author:
    id: str
    name: str

@dataclass(frozen=True)
class Book:
    id: str
    title: str
    author_ids: Tuple[str, ...]
    genres: Tuple[str, ...]
    tags: Tuple[str, ...]
    year: int

@dataclass(frozen=True)
class User:
    id: str
    name: str

@dataclass(frozen=True)
class Rating:
    user_id: str
    book_id: str
    value: int  # 1..5

@dataclass(frozen=True)
class Tag:
    id: str
    name: str
    parent_id: Optional[str] = None

@dataclass(frozen=True)
class Genre:
    id: str
    name: str
    parent_id: Optional[str] = None
