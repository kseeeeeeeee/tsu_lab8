"""Точка входа приложения «Коллекция фильмов»."""

from tsu_lab8.mvc.controller import MovieController
from tsu_lab8.mvc.model import MovieModel
from tsu_lab8.mvc.view import MovieView


def main() -> None:
    """Создаёт компоненты MVC и запускает приложение."""
    model = MovieModel()
    view = MovieView()
    controller = MovieController(model, view)
    controller.run()


if __name__ == "__main__":
    main()
