
import pygame, random
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")
        var = random.uniform(20,50)
        new1 = self.velocity.rotate(var)
        new2 = self.velocity.rotate(-var)
        newrad = self.radius - ASTEROID_MIN_RADIUS
        ast1 = Asteroid(self.position.x, self.position.y, newrad)
        ast2 = Asteroid(self.position.x, self.position.y, newrad)
        ast1.velocity = new1 * 1.2
        ast2.velocity = new2 * 1.2
