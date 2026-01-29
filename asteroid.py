import pygame
from constants import *
from circleshape import CircleShape
from logger import log_event
import random
from explosion import Explosion

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += (self.velocity * dt)
    
    def split(self):
        self.kill()
        # spawn explosion
        explosion = Explosion(self.position.x, self.position.y, self.radius)
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        # asteroid big enough to split
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        vel_1 = self.velocity.rotate(angle)
        vel_2 = self.velocity.rotate(-angle)
        radius = self.radius - ASTEROID_MIN_RADIUS
        # spawn two new asteroids
        asteroid_1 = Asteroid(self.position.x, self.position.y, radius)
        asteroid_1.velocity = vel_1 * 1.2
        asteroid_2 = Asteroid(self.position.x, self.position.y, radius)
        asteroid_2.velocity = vel_2 * 1.2
