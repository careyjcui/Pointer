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

# game variables
score = 0
lives = 5

# circle variables
circleRadius = 33
circlePos = [random.randint(circleRadius, 1280 - circleRadius), random.randint(circleRadius, 720 - circleRadius)]
discoveredCirclePos = [-50, -50]

# arrow variables
arrowsPos = [[320 - 75 / 2, 240 - 75 / 2], [640 - 75 / 2, 240 - 75 / 2], [960 - 75 / 2, 240 - 75 / 2], [320 - 75 / 2, 480 - 75 / 2], [640 - 75 / 2, 480 - 75 / 2], [960 - 75 / 2, 480 - 75 / 2]]
arrowsSurface = [pygame.Surface((75, 75)), pygame.Surface((75, 75)), pygame.Surface((75, 75)), pygame.Surface((75, 75)), pygame.Surface((75, 75)), pygame.Surface((75, 75))]
# draw the arrows on their surfaces
for i in range(6):
    pygame.draw.polygon(arrowsSurface[i], "purple", [(0, 0), (0, 75), (75 / 2, 0)])
    pygame.draw.polygon(arrowsSurface[i], "purple", [(75, 0), (75, 75), (75 / 2, 0)])
    pygame.draw.polygon(arrowsSurface[i], "purple", [(0, 75), (75, 75), (75 / 2, 50)])
rotatedArrowsSurface = [None for i in range(6)]

while running:
    # poll for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mousePos = pygame.mouse.get_pos()
            # collision detection between cursor and hidden circle
            if math.sqrt((mousePos[0] - circlePos[0]) ** 2 + (mousePos[1] - circlePos[1]) ** 2) <= circleRadius:
                discoveredCirclePos = circlePos
                circlePos = [random.randint(circleRadius, 1280 - circleRadius), random.randint(circleRadius, 720 - circleRadius)]
                score += 1
            else:
                lives -= 1

    # game logic
    # rotate the arrows
    for i in range(6):
        rotatedArrowsSurface[i] = pygame.transform.rotate(arrowsSurface[i], -(math.degrees(math.atan2(circlePos[1] - (arrowsPos[i][1] + 75 / 2), circlePos[0] - (arrowsPos[i][0] + 75 / 2))) + 90))

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("purple")

    # draw game elements
    # draw the arrows
    for i in range(6):
        screen.blit(rotatedArrowsSurface[i], arrowsPos[i])
    pygame.draw.circle(screen, "red", discoveredCirclePos, circleRadius)

    # flip() the display
    pygame.display.flip()

    clock.tick(60) # limits FPS to 60

pygame.quit()