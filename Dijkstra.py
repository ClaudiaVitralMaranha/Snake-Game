from Settings import Settings

class Node:
    def __init__(self, pos, cost, parent=None):
        self.pos = pos
        self.cost = cost
        self.parent = parent


class Dijkstra:
    def __init__(self, snake, food, obstacles):
        self.snake = snake
        self.food = food
        self.obstacles = set(obstacles)

    def get_neighbors(self, pos):
        x, y = pos
        moves = [(1,0), (-1,0), (0,1), (0,-1)]
        neighbors = []

        body_blocked = set(self.snake.body[:-1])

        for dx, dy in moves:
            nx, ny = x + dx, y + dy

            if 1 <= nx < Settings.grid_width - 1 and 1 <= ny < Settings.grid_heigth - 1:

                if (nx, ny) in body_blocked:
                    continue

                if (nx, ny) in self.obstacles:
                    continue

                neighbors.append((nx, ny))

        return neighbors

    def build_path(self, node):
        path = []
        while node:
            path.append(node.pos)
            node = node.parent
        return path[::-1]

    def find_path(self):
        start = self.snake.body[0]
        goal = self.food.position

        open_list = []
        closed = set()

        open_list.append(Node(start, 0))

        while open_list:
            current = open_list[0]

            for node in open_list:
                if node.cost < current.cost:
                    current = node


            if current.pos == goal:
                return self.build_path(current)

            open_list.remove(current)
            closed.add(current.pos)

            for neighbor in self.get_neighbors(current.pos):
                if neighbor in closed:
                    continue

                new_cost = current.cost + 1

                existing = next((n for n in open_list if n.pos == neighbor), None)

                if not existing:
                    open_list.append(Node(neighbor, new_cost, current))
                elif new_cost < existing.cost:
                    existing.cost = new_cost
                    existing.parent = current

        return None

