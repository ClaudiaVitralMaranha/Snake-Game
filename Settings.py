import pygame
import random
import sys

class Settings:
    cell_size = 20
    grid_width = 30
    grid_heigth = 20
    width = cell_size * grid_width
    heigth = cell_size * grid_heigth
    fps = 10

    background_color = (0, 0, 0)
    grid_color = (40, 40, 40)
    snake_color = (200, 162, 200)
    snake_head_color = (52, 21, 57)
    food_color = (200, 0, 0)
    score_color = (255, 255, 255)
    wall_color = (200, 200, 200)

    
    GRID = [(i, j) for i in range(30) for j in range(20)]

    def get_neighbors(self, position):
        x, y = position
        neighbors = [
            (x + 1, y),
            (x - 1, y),
            (x, y + 1),
            (x, y - 1)
        ]
        return [pos for pos in neighbors if pos in self.GRID]

    @staticmethod
    def distance(pos1, pos2):
        x1, y1 = pos1
        x2, y2 = pos2
        return abs(x2 - x1) + abs(y2 - y1)


settings = Settings()
ADJACENCY_DICT = {
    pos: settings.get_neighbors(pos)
    for pos in settings.GRID
}