import pygame
from Settings import Settings

class Draw_cell:
    @staticmethod
    def draw(surface, pos, color):
        x, y = pos
        rect = pygame.Rect(
            x * Settings.cell_size,
            y * Settings.cell_size,
            Settings.cell_size,
            Settings.cell_size
        )
        pygame.draw.rect(surface, color, rect)
