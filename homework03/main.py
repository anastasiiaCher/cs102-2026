import pathlib

from life import GUI, UI, Console, GameOfLife


def main() -> None:
    print("Игра Жизнь")
    print("Выберите интерфейс:")
    print("1 - Консольный")
    print("2 - Графический")

    choice = input("Ваш выбор: ")

    print("\nВыберите начальное состояние:")
    print("1 - Случайная генерация")
    print("2 - Загрузка из файла")

    start_choice = input("Ваш выбор: ")

    try:
        if start_choice == "2":
            filename = input("Введите путь к файлу: ")

            life = GameOfLife.from_file(pathlib.Path(filename))

            life.max_generations = 100

        else:
            life = GameOfLife((24, 80), randomize=True, max_generations=100)
        ui: UI
        if choice == "1":
            ui = Console(life)
            ui.run()

        elif choice == "2":
            ui = GUI(life, cell_size=15, speed=10)
            ui.run()

        else:
            print("Неверный выбор интерфейса.")

    except (ValueError, FileNotFoundError) as error:
        print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()

# aaa
