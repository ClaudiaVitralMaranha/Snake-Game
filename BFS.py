import pygame
from Settings import *

class BFS:
    def __init__(self, snake):
        self.snake = snake
        self.directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    def is_position_free(self, position):
        x, y = position
        if x < 0 or x >= 30 or y < 0 or y >= 30:
            return False
        if position in self.snake.body:
                return False
        return True
    
    def get_neighbors(self, node):
        neighbors = []
        x, y = node
        for dx, dy in self.directions:
            neighbors.append((x + dx, y + dy))
        return neighbors

    def find_path(self, start, end):
        start = tuple(start)
        end = tuple(end)

        queue = [start]
        visited = {start}
        prev = {start: None}

        while queue:
            node = queue.pop(0)
            if node == end:
                break

            for next_node in ADJACENCY_DICT[node]:
                next_node = tuple(next_node)

                if self.is_position_free(next_node) and next_node not in visited:
                    queue.append(next_node)
                    visited.add(next_node)
                    prev[next_node] = node
        
        if end not in prev:
            return []

        path = []
        current = end

        while current != start:
            path.insert(0, current)
            current = prev[current]

        return path
