
# Рябчук Лілія
# Лабораторна робота №4
# Варіант 4

import random


class Maze:
    def __init__(self):
        self.size = 25
        self.field = [
            ["#"] * self.size
            for _ in range(self.size)
        ]

        self.entrance = (0, 1)
        self.exit = (24, 23)

        self.generate()

        self.field[0][1] = " "
        self.field[24][23] = " "

    def generate(self):
        stack = [(1, 1)]
        self.field[1][1] = " "

        while stack:
            x, y = stack[-1]
            neighbors = []

            for dx, dy in [
                (0, 2), (0, -2),
                (2, 0), (-2, 0)
            ]:
                nx, ny = x + dx, y + dy

                if (
                    0 < nx < self.size - 1
                    and 0 < ny < self.size - 1
                    and self.field[ny][nx] == "#"
                ):
                    neighbors.append((nx, ny))

            if neighbors:
                nx, ny = random.choice(neighbors)

                self.field[(y + ny) // 2][
                    (x + nx) // 2
                ] = " "

                self.field[ny][nx] = " "
                stack.append((nx, ny))
            else:
                stack.pop()

    def show(self, player):
        print("   " + "".join(
            str(i // 10) for i in range(self.size)
        ))
        print("   " + "".join(
            str(i % 10) for i in range(self.size)
        ))

        for y in range(self.size):
            line = ""

            for x in range(self.size):
                if (x, y) == (player.x, player.y):
                    line += "P"
                elif (x, y) == self.exit:
                    line += "E"
                else:
                    line += self.field[y][x]

            print(f"{y:02} {line}")


class Player:
    def __init__(self, maze):
        self.x, self.y = maze.entrance

    def move(self, x, y, maze):
        if not (
            0 <= x < maze.size
            and 0 <= y < maze.size
        ):
            print("Координати за межами поля.")
            return

        if abs(x - self.x) + abs(y - self.y) != 1:
            print("Можна рухатися лише на одну клітинку.")
            return

        if maze.field[y][x] == "#":
            print("Тут стіна!")
            return

        self.x = x
        self.y = y


class Game:
    def __init__(self):
        self.maze = Maze()
        self.player = Player(self.maze)

    def run(self):
        print("Гра «Лабіринт»")
        print("P — гравець, E — вихід, # — стіна")
        print("Вводьте координати x y через пробіл.")
        print("Для завершення введіть exit.")

        while True:
            self.maze.show(self.player)

            if (
                self.player.x,
                self.player.y
            ) == self.maze.exit:
                print("Вітаю! Ви перемогли!")
                break

            print(
                "Поточна позиція:",
                self.player.x,
                self.player.y
            )

            command = input("Введіть x y: ")

            if command.lower() == "exit":
                print("Гру завершено.")
                break

            try:
                x, y = map(int, command.split())
                self.player.move(x, y, self.maze)
            except ValueError:
                print("Введіть два цілих числа.")


game = Game()
game.run()
