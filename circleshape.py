import pygame

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # sub-classes must override
        pass

    def update(self, dt):
        # sub-classes must override
        pass
    
    def collision(self, other):
        # distance = pygame.math.Vector2.distance_to(self.position, c_shape.position)
        # if distance < (self.radius + c_shape.radius):
        #     return True
        # else:
        #     return False
        # The reason we can use position.distance_to(other.position) is that the position is already a Vector2 value
        # and all the Vector2 vectors can be used on it. 
        return self.position.distance_to(other.position) <= self.radius + other.radius