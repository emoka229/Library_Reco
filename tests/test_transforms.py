from core.domain import Rating
from core.transforms import add_rating, avg_rating_for_book

def test_avg_empty():
    assert avg_rating_for_book(tuple(), "b1") == 0.0

def test_add_and_avg():
    r1 = Rating(user_id="u1", book_id="b1", value=5)
    r2 = Rating(user_id="u2", book_id="b1", value=3)
    rs = add_rating(tuple(), r1)
    rs = add_rating(rs, r2)
    assert abs(avg_rating_for_book(rs, "b1") - 4.0) < 1e-6
