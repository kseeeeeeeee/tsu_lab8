from tsu_lab8.mvc.controller import MovieController
from tsu_lab8.mvc.model import MovieModel
from tsu_lab8.mvc.view import MovieView


def create_controller():
    model = MovieModel()
    view = MovieView()
    controller = MovieController(model, view)
    return model, controller


def test_controller_adds_movie(monkeypatch, capsys):
    model, controller = create_controller()
    answers = iter(["Interstellar", "2014", "Фантастика", "8.7"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    controller.add_movie()

    assert len(model.get_movies()) == 1
    assert model.get_movies()[0].title == "Interstellar"
    assert "успешно добавлен" in capsys.readouterr().out


def test_controller_handles_invalid_movie_data(monkeypatch, capsys):
    model, controller = create_controller()
    answers = iter(["Interstellar", "не год", "Фантастика", "8.7"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    controller.add_movie()

    assert model.get_movies() == []
    assert "Ошибка:" in capsys.readouterr().out


def test_controller_shows_movies(capsys):
    model, controller = create_controller()
    model.add_movie("Interstellar", 2014, "Фантастика", 8.7)

    controller.show_movies()

    output = capsys.readouterr().out
    assert "Interstellar" in output
    assert "Фантастика" in output


def test_controller_finds_movie(monkeypatch, capsys):
    model, controller = create_controller()
    model.add_movie("Interstellar", 2014, "Фантастика", 8.7)
    monkeypatch.setattr("builtins.input", lambda _: "Interstellar")

    controller.find_movie()

    assert "Interstellar" in capsys.readouterr().out


def test_controller_removes_movie(monkeypatch, capsys):
    model, controller = create_controller()
    model.add_movie("Interstellar", 2014, "Фантастика", 8.7)
    monkeypatch.setattr("builtins.input", lambda _: "Interstellar")

    controller.remove_movie()

    assert model.get_movies() == []
    assert "успешно удалён" in capsys.readouterr().out


def test_controller_handles_unknown_command(monkeypatch, capsys):
    _, controller = create_controller()
    answers = iter(["неизвестная команда", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    controller.run()

    output = capsys.readouterr().out
    assert "Неизвестная команда" in output
    assert "Работа приложения завершена" in output
