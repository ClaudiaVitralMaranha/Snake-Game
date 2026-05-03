import random
from Settings import Settings
from Draw_cell import Draw_cell
import pygame

class Food:
    def __init__(self, snake):
        self.snake = snake
        self.position = self.generate_position()
        self.image = pygame.image.load("sprite.apple2.png")
        

    def generate_position(self):
        while True:
            x = random.randint(0 + 2, Settings.grid_width - 2)
            y = random.randint(0 + 2, Settings.grid_heigth - 2)
            if (x, y) not in self.snake.body:
                return (x, y)

    def draw(self, surface):
        cell = Settings.cell_size
        x = self.position[0] * cell
        y = self.position[1] * cell
        surface.blit(self.image, (x, y))

   




        