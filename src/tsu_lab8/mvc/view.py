"""Представление приложения «Коллекция фильмов»."""


class MovieView:
    """Отвечает за отображение информации пользователю."""

    def show_menu(self) -> None:
        """Показывает главное меню."""
        print("\n=== КОЛЛЕКЦИЯ ФИЛЬМОВ ===")
        print("1. Добавить фильм")
        print("2. Показать все фильмы")
        print("3. Найти фильм")
        print("4. Удалить фильм")
        print("0. Выход")

    def get_choice(self) -> str:
        """Получает выбор пользователя."""
        return input("Выберите действие: ").strip()

    def get_movie_data(self) -> tuple[str, int, str, float]:
        """Запрашивает данные нового фильма."""
        title = input("Название фильма: ").strip()
        year = int(input("Год выпуска: "))
        genre = input("Жанр: ").strip()
        rating = float(input("Рейтинг (0–10): "))

        return title, year, genre, rating

    def get_movie_title(self) -> str:
        """Запрашивает название фильма."""
        return input("Введите название фильма: ").strip()

    def show_movies(self, movies) -> None:
        """Отображает список фильмов."""
        if not movies:
            print("Коллекция фильмов пуста.")
            return

        print("\n--- СПИСОК ФИЛЬМОВ ---")

        for movie in movies:
            print(
                f"{movie.title} | {movie.year} | "
                f"{movie.genre} | Рейтинг: {movie.rating}"
            )

    def show_movie(self, movie) -> None:
        """Отображает найденный фильм."""
        if movie is None:
            print("Фильм не найден.")
            return

        print(
            f"{movie.title} | {movie.year} | "
            f"{movie.genre} | Рейтинг: {movie.rating}"
        )

    def show_message(self, message: str) -> None:
        """Отображает сообщение пользователю."""
        print(message)

    def show_error(self, message: str) -> None:
        """Отображает сообщение об ошибке."""
        print(f"Ошибка: {message}")
