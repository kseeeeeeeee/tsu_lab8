import pytest

from tsu_lab8.mvc.model import MovieModel


def test_add_movie():
    model = MovieModel()
    model.add_movie("Interstellar", 2014, "Фантастика", 8.7)

    movies = model.get_movies()

    assert len(movies) == 1
    assert movies[0].title == "Interstellar"
    assert movies[0].year == 2014
    assert movies[0].genre == "Фантастика"
    assert movies[0].rating == 8.7


def test_movie_title_is_stripped():
    model = MovieModel()
    model.add_movie("  Interstellar  ", 2014, "Фантастика", 8.7)

    assert model.get_movies()[0].title == "Interstellar"


@pytest.mark.parametrize("title", ["", "   "])
def test_empty_title_is_rejected(title):
    model = MovieModel()

    with pytest.raises(ValueError):
        model.add_movie(title, 2014, "Фантастика", 8.7)


def test_empty_genre_is_rejected():
    model = MovieModel()

    with pytest.raises(ValueError):
        model.add_movie("Interstellar", 2014, "   ", 8.7)


@pytest.mark.parametrize("year", [1887, 0, -1])
def test_invalid_year_is_rejected(year):
    model = MovieModel()

    with pytest.raises(ValueError):
        model.add_movie("Interstellar", year, "Фантастика", 8.7)


@pytest.mark.parametrize("rating", [-1, 10.1])
def test_invalid_rating_is_rejected(rating):
    model = MovieModel()

    with pytest.raises(ValueError):
        model.add_movie("Interstellar", 2014, "Фантастика", rating)


def test_find_movie():
    model = MovieModel()
    model.add_movie("Interstellar", 2014, "Фантастика", 8.7)

    movie = model.find_movie("interstellar")

    assert movie is not None
    assert movie.title == "Interstellar"


def test_find_missing_movie():
    model = MovieModel()

    assert model.find_movie("Unknown") is None


def test_remove_movie():
    model = MovieModel()
    model.add_movie("Interstellar", 2014, "Фантастика", 8.7)

    result = model.remove_movie("Interstellar")

    assert result is True
    assert model.get_movies() == []


def test_remove_missing_movie():
    model = MovieModel()

    assert model.remove_movie("Unknown") is False


def test_get_movies_returns_copy():
    model = MovieModel()
    model.add_movie("Interstellar", 2014, "Фантастика", 8.7)

    movies = model.get_movies()
    movies.clear()

    assert len(model.get_movies()) == 1
