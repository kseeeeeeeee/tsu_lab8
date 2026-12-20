"""Модель данных приложения «Коллекция фильмов»."""

from dataclasses import dataclass


@dataclass
class Movie:
    """Представляет один фильм."""

    title: str
    year: int
    genre: str
    rating: float


class MovieModel:
    """Управляет коллекцией фильмов."""

    def __init__(self):
        self._movies = []

    def add_movie(
        self,
        title: str,
        year: int,
        genre: str,
        rating: float,
    ) -> None:
        """Добавляет фильм после проверки данных."""
        title = title.strip()
        genre = genre.strip()

        if not title:
            raise ValueError("Название фильма не может быть пустым")

        if not genre:
            raise ValueError("Жанр фильма не может быть пустым")

        if not isinstance(year, int) or isinstance(year, bool):
            raise ValueError("Год должен быть целым числом")

        if year < 1888:
            raise ValueError("Год выпуска не может быть раньше 1888")

        if not isinstance(rating, (int, float)) or isinstance(rating, bool):
            raise ValueError("Рейтинг должен быть числом")

        if not 0 <= rating <= 10:
            raise ValueError("Рейтинг должен быть от 0 до 10")

        movie = Movie(title, year, genre, float(rating))
        self._movies.append(movie)

    def get_movies(self) -> list[Movie]:
        """Возвращает копию списка фильмов."""
        return self._movies.copy()

    def find_movie(self, title: str) -> Movie | None:
        """Ищет фильм по названию без учёта регистра."""
        normalized_title = title.strip().casefold()

        for movie in self._movies:
            if movie.title.casefold() == normalized_title:
                return movie

        return None

    def remove_movie(self, title: str) -> bool:
        """Удаляет фильм по названию."""
        movie = self.find_movie(title)

        if movie is None:
            return False

        self._movies.remove(movie)
        return True
