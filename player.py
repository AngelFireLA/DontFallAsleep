JUMP_FORCE = -7
GRAVITY = 0.3
MAX_VELOCITY = 10
SPEED = 4
class Player:
    def __init__(self, x, y, image):
        self.x = x
        self.y = y
        self.dx = 0
        self.dy = 0
        self.image = image

    def move(self, x, y):
        self.x = x
        self.y = y

    def draw(self, surface):
        surface.blit(self.image, (self.x, self.y))

    def update(self, surface):
        self.draw(surface)
        self.dy = min(max(self.dy + GRAVITY, -MAX_VELOCITY), MAX_VELOCITY)
        self.x += self.dx
        if self.dy <= 0 or self.y < 500:
            self.y += self.dy
