import pygame

class Flake:
    def __init__(self, x, y, size, speed, color):
        self.x = x
        self.y = y
        self.size = size
        self.speed = speed
        self.color = color

    def update(self):
        self.y += self.speed

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, (self.x, self.y, self.size, self.size))

    def hit(self, pos):
        rect = pygame.Rect(self.x, self.y, self.size, self.size)
        return rect.collidepoint(pos)

    def reached_bottom(self, height):
        return self.y + self.size >= height