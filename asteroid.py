from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH )

    def update(self, dt):
        self.position += (self.velocity * dt)
    
    def split(self):
        self.kill() # remove the main astorid object
        if self.radius <= ASTEROID_MIN_RADIUS:
            return # smaller astroid directly remove, splitting
    
        # otherwise
        log_event("asteroid_split")
        random_angle = random.uniform(21,50)

        first_asteroid_direction = self.velocity.rotate(random_angle)
        second_asteroid_direction = self.velocity.rotate(-random_angle)

        new_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid1 = Asteroid(self.position.x,self.position.y, new_asteroid_radius)
        asteroid2 = Asteroid(self.position.x,self.position.y, new_asteroid_radius)

        asteroid1.velocity = first_asteroid_direction * 1.2
        asteroid2.velocity = second_asteroid_direction * 1.2

