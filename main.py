import pygame
import random

# general setup
pygame.init()
WINDOW_WIDTH, WINDOW_HEIGHT = 1280, 720
display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('Space Shooter')
running = True

# plain surface
surf = pygame.Surface((100, 200))
surf.fill('red')
x = 100

# importing images
player_surf = pygame.image.load('images/player.png').convert_alpha()
star_surf = pygame.image.load('images/star.png').convert_alpha()
start_position = [(random.randint(
    0, WINDOW_WIDTH), random.randint(0, WINDOW_HEIGHT)) for pos in range(20)]

# game loop

while running:

    # event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # draw game
    # fill window
    display_surface.fill('darkgray')
    display_surface.blit(player_surf, (x, 150))
    for pos in start_position:
        display_surface.blit(star_surf, pos)
    # update window
    x += 0.1
    pygame.display.update()

# exit pygame
pygame.quit()
