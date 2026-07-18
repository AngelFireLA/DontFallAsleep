from player import Player, SPEED, JUMP_FORCE

import pygame
from utils import COLORS
pygame.init()

# create pygame window and basic loop
window = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Don't Fall Asleep")

character = pygame.image.load("assets/images/alex_doakes.png").convert_alpha()
character = pygame.transform.smoothscale(character, (81, 200))
player = Player(640, 0, character)
running = True
clock = pygame.time.Clock()
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    window.fill(COLORS["sky_blue"])
    if pygame.key.get_pressed()[pygame.K_LEFT]:
        player.dx = -SPEED
    elif pygame.key.get_pressed()[pygame.K_RIGHT]:
        player.dx = SPEED
    else:
        player.dx = 0
    if pygame.key.get_pressed()[pygame.K_UP]:
        player.dy += JUMP_FORCE

    player.update(window)
    pygame.display.flip()
    clock.tick(60)