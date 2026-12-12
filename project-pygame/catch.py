import pygame
pygame.init()

screen = pygame.display.set_mode((____, ____))
pygame.display.set_caption("____")   # your game's name
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.____:   # window close button
            running = False

    screen.fill((____, ____, ____))     # background color, 0-255 each
    pygame.display.flip()
    clock.tick(60)

pygame.quit()