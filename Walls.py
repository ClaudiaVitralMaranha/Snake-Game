import random
import pygame
from Settings import Settings


class Walls:
    positions = []

    @staticmethod
    def create():
        Walls.positions.clear()

        for x in range(Settings.grid_width):
            Walls.positions.append((x, 0))
            Walls.positions.append((x, Settings.grid_heigth - 1))

        for y in range(Settings.grid_heigth):
            Walls.positions.append((0, y))
            Walls.positions.append((Settings.grid_width - 1, y))

        amount = 20
        while len(Walls.positions) < (amount + (Settings.grid_width * 2 + Settings.grid_heigth * 2)):
            x = random.randint(2, Settings.grid_width - 3)
            y = random.randint(2, Settings.grid_heigth - 3)
            pos = (x, y)

            if pos not in Walls.positions:
                Walls.positions.append(pos)

    @staticmethod
    def draw(screen):
        for x, y in Walls.positions:
            rect = pygame.Rect(
                x * Settings.cell_size,
                y * Settings.cell_size,
                Settings.cell_size,
                Settings.cell_size,
            )
            pygame.draw.rect(screen, Settings.wall_color, rect)

