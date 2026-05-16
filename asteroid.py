import pygame, random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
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
    new_angle = random.uniform(20, 50)
    new_direction_1 = self.velocity.rotate(new_angle)
    new_direction_2 = self.velocity.rotate(-new_angle)
    new_radius = self.radius - ASTEROID_MIN_RADIUS
    asteroid_1 = Asteroid(*self.position, new_radius)
    asteroid_2 = Asteroid(*self.position, new_radius)
    asteroid_1.velocity = new_direction_1 * 1.2
    asteroid_2.velocity = new_direction_2 * 1.2

