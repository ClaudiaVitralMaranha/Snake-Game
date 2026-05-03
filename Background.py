import pygame
from Settings import Settings

class Background:
    @staticmethod
    def draw(surface):
        cell = Settings.cell_size
        color1 = (190, 240, 100)   
        color2 = (150, 200, 65)   

        rows = Settings.heigth // cell
        cols = Settings.width // cell

        for y in range(rows):
            for x in range(cols):
                if (x + y) % 2 == 0:
                    color = color1
                else:
                    color = color2

                rect = pygame.Rect(x * cell, y * cell, cell, cell)
                pygame.draw.rect(surface, color, rect)
