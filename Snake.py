from Settings import Settings
from Draw_cell import Draw_cell
import pygame

class Snake:
    def __init__(self):
        x = Settings.grid_width // 2
        y = Settings.grid_heigth // 2
        self.body = [(x, y), (x - 1, y), (x - 2, y)]
        self.direction = (1, 0)
        self.head_sprite = pygame.image.load("snake.pixel.png")
        self.head_sprite = pygame.transform.scale(self.head_sprite, (Settings.cell_size, Settings.cell_size))
        self.body_sprite = pygame.image.load("snake.body.png")
        self.body_sprite = pygame.transform.scale(self.body_sprite, (Settings.cell_size, Settings.cell_size))
        self.tail_sprite = pygame.image.load("snake.tail.png")
        self.tail_sprite = pygame.transform.scale(self.tail_sprite, (Settings.cell_size, Settings.cell_size))

    def change_direction(self, new_direction):
        dx, dy = self.direction
        ndx, ndy = new_direction

        if (dx + ndx, dy + ndy) != (0, 0):
            self.direction = new_direction

    def move(self):
        head = self.body[0]
        dx, dy = self.direction

        new_head = (head[0] + dx, head[1] + dy)

        if(new_head[0]<0 or new_head[0] >= Settings.grid_width -1 or new_head[1]<0 or new_head[1] >= Settings.grid_heigth-1):
            return False

        if new_head in self.body:
            return False

        self.body.insert(0, new_head)
        return True

    def remove(self):
        self.body.pop()

    def draw(self, surface):
        length = len(self.body)
        for i, segment in enumerate(self.body):
            x, y = segment
            px = x * Settings.cell_size
            py = y * Settings.cell_size
            
            if i == 0:
                sprite = self.head_sprite

                if self.direction == (1, 0):     
                    sprite = pygame.transform.rotate(self.head_sprite, 0)
                elif self.direction == (-1, 0):  
                    sprite = pygame.transform.rotate(self.head_sprite, 180)
                elif self.direction == (0, -1):  
                    sprite = pygame.transform.rotate(self.head_sprite, 90)
                elif self.direction == (0, 1):   
                    sprite = pygame.transform.rotate(self.head_sprite, -90)

                surface.blit(sprite, (px, py))

            elif i == length -1:

                prev = self.body[i-1]

                dx = x - prev[0]
                dy = y - prev[1]

                sprite = self.tail_sprite

                if dx == 1:
                    sprite = pygame.transform.rotate(self.tail_sprite, 0)

                elif dx == -1:
                    sprite = pygame.transform.rotate(self.tail_sprite, 180)

                elif dy == 1:
                    sprite = pygame.transform.rotate(self.tail_sprite, -90)

                elif dy == -1:
                    sprite = pygame.transform.rotate(self.tail_sprite, 90)

                surface.blit(sprite, (px, py))

            else:

                surface.blit(self.body_sprite, (px, py))
    
    def move_to(self, next_pos):
        head = self.body[0]
        dx = next_pos[0] - head[0]
        dy = next_pos[1] - head[1]
        self.change_direction((dx, dy))

    

    