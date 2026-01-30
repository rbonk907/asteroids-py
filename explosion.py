import pygame
from constants import *
from circleshape import CircleShape
import math

class Explosion(CircleShape):
    EXPLOSION_START_COLOR = pygame.Color(255, 125, 0, 255)
    EXPLOSION_END_COLOR = pygame.Color(255, 255, 255, 255)
    
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.start_time = 0
        self.color = self.EXPLOSION_START_COLOR
    
    def draw(self, screen):
        pygame.draw.circle(screen, self.color, self.position, self.radius, EXPLOSION_LINE_WIDTH)
    
    def update(self, dt):
        if self.color.a == 0:
            self.kill()
            return
        
        self.radius += (EXPLOSION_SPEED * dt)

        if self.start_time == 0:
            self.start_time = pygame.time.get_ticks() / 1000
        elapsed_time = pygame.time.get_ticks() / 1000 - self.start_time
        t = abs(math.sin(elapsed_time))
        
        if self.radius <= ASTEROID_MAX_RADIUS * 3:
            # linear interpolate color
            self.color = self.EXPLOSION_START_COLOR.lerp(self.EXPLOSION_END_COLOR, t)
        else:
            # fade out the explosion after it exapnds to a certain radius
            alpha = int(self.color.a - (EXPLOSION_FADE_SPEED * dt))
            self.color.a = max(0, alpha) 
            
        