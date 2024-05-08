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
import pygame, random, math

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

# circle variables
circleRadius = 33
circlePos = [random.randint(circleRadius, 1280 - circleRadius), random.randint(circleRadius, 720 - circleRadius)]

# arrow variables
arrowPos = [640, 360]
arrowSurface = pygame.Surface((75, 75))
pygame.draw.polygon(arrowSurface, "purple", [(0, 0), (0, 75), (75 / 2, 0)])
pygame.draw.polygon(arrowSurface, "purple", [(75, 0), (75, 75), (75 / 2, 0)])
pygame.draw.polygon(arrowSurface, "purple", [(0, 75), (75, 75), (75 / 2, 50)])

while running:
    # poll for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            circlePos = [random.randint(circleRadius, 1280 - circleRadius), random.randint(circleRadius, 720 - circleRadius)]

    # game logic
    rotatedArrowSurface = pygame.transform.rotate(arrowSurface, -(math.degrees(math.atan2(circlePos[1] - (arrowPos[1] + 75 / 2), circlePos[0] - (arrowPos[0] + 75 / 2))) + 90))

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("purple")

    # draw game elements
    screen.blit(rotatedArrowSurface, arrowPos)
    pygame.draw.circle(screen, "red", circlePos, circleRadius)

    # flip() the display
    pygame.display.flip()

    clock.tick(60) # limits FPS to 60

pygame.quit()