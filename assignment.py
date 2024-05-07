#-----------------------------------------------------------------------------
# Name:        Pointer.
# Purpose:     This is a puzzle game in which the player needs to find a hidden circle on the screen.
#              There are arrows on the screen which all point to the circle.
#              The goal is to trace the direction of the arrows in order to accurately locate the hidden circle.
#
# Author:      Carey Cui
# Created:     07-May-2024
# Updated:     
#-----------------------------------------------------------------------------
#I think this project deserves a level XXXXXX because ...
#
#Features Added:
#   ...
#   ...
#   ...
#-----------------------------------------------------------------------------
import pygame, random

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

# circle variables
circleRadius = 33
circlePos = [random.randint(circleRadius, 1280 - circleRadius), random.randint(circleRadius, 720 - circleRadius)]

while running:
    # poll for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("purple")

    # RENDER YOUR GAME HERE
    pygame.draw.circle(screen, "red", circlePos, circleRadius)

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60) # limits FPS to 60

pygame.quit()