from circleshape import CircleShape
import pygame
import constants
import random
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)

    def update(self,dt:float) -> None:
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        log_event('asteroid_split')
        theta = random.uniform(20,50)
        first = self.velocity.rotate(theta)
        second = self.velocity.rotate(-theta)
        radii = self.radius - constants.ASTEROID_MIN_RADIUS
        ast1, ast2 = Asteroid(self.position.x, self.position.y, radii), Asteroid(self.position.x, self.position.y, radii)
        ast1.velocity = first * 1.2
        ast2.velocity = second * 1.2
