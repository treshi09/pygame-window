#Write a Python program to create an empty Pygame window.

import pygame
#initializes all Pygame modules
pygame.init()

#Creating a window with width and height
screen = pygame.display.set_mode((400, 500))

#Creating a loop so that the window stays open till I press the Q key
done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
            pygame.quit()
#Making the changes visible
    pygame.display.flip()