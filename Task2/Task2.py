def print_board(board):
    """
    Функция вывода игрового поля в консоль.
    Показывает координаты строк и столбцов для удобства игрока.
    """
    print("\n  0 1 2")  # верхняя строка с номерами столбцов
    for i in range(3):
        # вывод строки с номером и содержимым
        print(f"{i} " + " ".join(board[i]))
    print()


def check_winner(board, player):
    """
    Проверяет, выиграл ли текущий игрок.
    Победа — это 3 одинаковых символа (X или O) в ряд:
    по строке, столбцу или диагонали.
    """

    # Проверка строк
    for row in board:
        if all(cell == player for cell in row):
            return True

    # Проверка столбцов
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True

    # Проверка главной диагонали (слева направо)
    if all(board[i][i] == player for i in range(3)):
        return True

    # Проверка побочной диагонали (справа налево)
    if all(board[i][2 - i] == player for i in range(3)):
        return True

    # Если ни одно условие не выполнено — победы нет
    return False


def is_draw(board):
    """
    Проверяет, есть ли ничья.
    Ничья — когда на поле нет пустых клеток ("-"),
    но никто не выиграл.
    """
    return all(cell != "-" for row in board for cell in row)


def get_move(board, player):
    """
    Запрашивает у пользователя ход.
    Проверяет корректность ввода:
    - введены ли числа
    - входят ли координаты в диапазон 0–2
    - свободна ли выбранная клетка
    """
    while True:
        try:
            # Ввод координат (например: 1 2)
            coords = input(f"Игрок {player}, введи строку и столбец (например: 1 2): ").split()

            # Преобразуем ввод в числа
            row, col = int(coords[0]), int(coords[1])

            # Проверка диапазона координат
            if row not in range(3) or col not in range(3):
                print("❌ Координаты должны быть от 0 до 2")
                continue

            # Проверка занятости клетки
            if board[row][col] != "-":
                print("❌ Клетка уже занята")
                continue

            return row, col

        except (ValueError, IndexError):
            # Ошибка если введены не числа или не два значения
            print("❌ Введи ДВА числа через пробел!")


def main():
    """
    Главная функция игры.
    Управляет процессом:
    - инициализация поля
    - смена игроков
    - проверка победы или ничьей
    """

    # Создаём игровое поле 3x3, заполненное "-"
    board = [["-" for _ in range(3)] for _ in range(3)]

    # Первый игрок — X
    current_player = "X"

    print("🎮 Игра Крестики-нолики")
    print_board(board)

    # Основной игровой цикл
    while True:
        # Получаем ход от текущего игрока
        row, col = get_move(board, current_player)

        # Делаем ход
        board[row][col] = current_player

        # Выводим обновлённое поле
        print_board(board)

        # Проверка победы
        if check_winner(board, current_player):
            print(f"🏆 Игрок {current_player} победил!")
            break

        # Проверка ничьей
        if is_draw(board):
            print("🤝 Ничья!")
            break

        # Смена игрока
        current_player = "O" if current_player == "X" else "X"


# Точка входа в программу
if __name__ == "__main__":
    main()
