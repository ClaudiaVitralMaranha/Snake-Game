from Settings import Settings
import pygame

class Grid:
    @staticmethod
    def draw(surface):
        for x in range(0, Settings.width, Settings.cell_size):
            pygame.draw.line(surface, Settings.grid_color, (x, 0), (x, Settings.heigth))

        for y in range(0, Settings.heigth, Settings.cell_size):
            pygame.draw.line(surface, Settings.grid_color, (0, y), (Settings.width, y))

    