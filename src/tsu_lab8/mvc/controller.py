"""Контроллер приложения «Коллекция фильмов»."""

from tsu_lab8.mvc.model import MovieModel
from tsu_lab8.mvc.view import MovieView


class MovieController:
    """Связывает модель данных и пользовательское представление."""

    def __init__(self, model: MovieModel, view: MovieView):
        self.model = model
        self.view = view

    def add_movie(self) -> None:
        """Получает данные и добавляет фильм."""
        try:
            title, year, genre, rating = self.view.get_movie_data()
            self.model.add_movie(title, year, genre, rating)
            self.view.show_message("Фильм успешно добавлен.")
        except ValueError as error:
            self.view.show_error(str(error))

    def show_movies(self) -> None:
        """Показывает все фильмы."""
        self.view.show_movies(self.model.get_movies())

    def find_movie(self) -> None:
        """Ищет фильм по названию."""
        title = self.view.get_movie_title()
        movie = self.model.find_movie(title)
        self.view.show_movie(movie)

    def remove_movie(self) -> None:
        """Удаляет фильм по названию."""
        title = self.view.get_movie_title()

        if self.model.remove_movie(title):
            self.view.show_message("Фильм успешно удалён.")
        else:
            self.view.show_message("Фильм не найден.")

    def run(self) -> None:
        """Запускает главный цикл приложения."""
        while True:
            self.view.show_menu()
            choice = self.view.get_choice()

            if choice == "1":
                self.add_movie()
            elif choice == "2":
                self.show_movies()
            elif choice == "3":
                self.find_movie()
            elif choice == "4":
                self.remove_movie()
            elif choice == "0":
                self.view.show_message("Работа приложения завершена.")
                break
            else:
                self.view.show_error("Неизвестная команда.")
