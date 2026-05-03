import heapq
from Settings import settings
class AStar:

    def __init__(self, snake, food):
        self.snake = snake
        self.food = food
        self.width = settings.grid_width
        self.height = settings.grid_heigth

    def heuristic(self, a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def neighbors(self, node):

        moves = [
            (1, 0),
            (-1, 0),
            (0, 1),
            (0, -1)
        ]

        result = []

        for m in moves:

            r = node[0] + m[0]
            c = node[1] + m[1]

            if 0 <= r < self.width and 0 <= c < self.height:
                if(r, c) not in self.snake:
                    result.append((r, c))

        return result

    def search(self):

        start = self.snake[0]
        goal = self.food
        
        open_list = []
        heapq.heappush(open_list, (0, start))

        came_from = {}
        g_score = {start: 0}

        while open_list:

            _, current = heapq.heappop(open_list)

            if current == goal:
                return self.reconstruct(came_from, current)

            for neighbor in self.neighbors(current):

                tentative_g = g_score[current] + 1

                if neighbor not in g_score or tentative_g < g_score[neighbor]:

                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g

                    f = tentative_g + self.heuristic(neighbor, goal)

                    heapq.heappush(open_list, (f, neighbor))

        return None

    def reconstruct(self, came_from, current):

        path = [current]

        while current in came_from:
            current = came_from[current]
            path.append(current)

        path.reverse()

        return path