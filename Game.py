import pygame
import sys
from Settings import Settings
from Snake import Snake
from Food import Food
from Grid import Grid
from Background import Background
from Walls import Walls
from Dijkstra import Dijkstra
from BFS import BFS
from A_star import AStar

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((Settings.width, Settings.heigth))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 30)

        self.sound_eat = pygame.mixer.Sound("audio/eat.wav")
        self.sound_gameover = pygame.mixer.Sound("audio/gameover.wav")
        self.sound_move = pygame.mixer.Sound("audio/move.wav")

        self.snake = Snake()
        self.food = Food(self.snake)
        self.score = 0
        self.game_over = False

        #Walls.create()
        #self.obstacles = Walls.positions

    def reset(self):
        self.snake = Snake()
        self.food = Food(self.snake)
        self.score = 0
        self.game_over = False

        #Walls.create()
        #self.obstacles = Walls.positions

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.snake.change_direction((0, -1))
                        self.sound_move.play()
                    if event.key == pygame.K_DOWN:
                        self.snake.change_direction((0, 1))
                        self.sound_move.play()
                    if event.key == pygame.K_LEFT:
                        self.snake.change_direction((-1, 0))
                        self.sound_move.play()
                    if event.key == pygame.K_RIGHT:
                        self.snake.change_direction((1, 0))
                        self.sound_move.play()
                    if self.game_over and event.key == pygame.K_r:
                        self.reset()

            #if not self.game_over:
                #dijkstra = Dijkstra(self.snake, self.food, self.obstacles)
                #path = dijkstra.find_path()

                #if path and len(path) > 1:
                   # self.snake.move_to(path[1])
            
            #if not self.game_over:
                #bfs = BFS(self.snake)
                #path = bfs.find_path(self.snake.body[0], self.food.position)

                #if path:
                    #next_cell = path[0]
                    #self.snake.move_to(next_cell)
                #else:
                    #self.snake.move_random()
            
            if not self.game_over:
                a_star = AStar(self.snake.body, self.food.position)
                path = a_star.search()

            if path and len(path) > 1:
                next_cell = path[1]
                self.snake.move_to(next_cell)
            else:
                self.snake.move_random()
                
                

            if not self.game_over:
                alive = self.snake.move()
                if not alive:
                    self.sound_gameover.play()
                    self.game_over = True

                if self.snake.body[0] == self.food.position:
                    self.score += 1
                    self.sound_eat.play()
                    self.food = Food(self.snake)
                else:
                    self.snake.remove()

            Background.draw(self.screen)
            Grid.draw(self.screen)
            #Walls.draw(self.screen)
            self.snake.draw(self.screen)
            self.food.draw(self.screen)

            score_text = self.font.render(
                f"Score: {self.score}", True, Settings.score_color
            )
            self.screen.blit(score_text, (10, 10))

            if self.game_over:
                txt = self.font.render(
                    "GAME OVER - Pressione R", True, (255, 0, 0)
                )
                self.screen.blit(
                    txt,
                    (Settings.width // 2 - 120, Settings.heigth // 2),
                )

            pygame.display.flip()
            self.clock.tick(Settings.fps)


if __name__ == "__main__":
    game = Game()
    game.run()

